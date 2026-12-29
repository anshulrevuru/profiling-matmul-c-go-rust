#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
static double now_seconds(void) {
    LARGE_INTEGER freq, counter;
    QueryPerformanceFrequency(&freq);
    QueryPerformanceCounter(&counter);
    return (double)counter.QuadPart / (double)freq.QuadPart;
}
#else
static double now_seconds(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec + (double)ts.tv_nsec * 1e-9;
}
#endif

static inline int min_int(int a, int b) {
    return a < b ? a : b;
}

static void init_matrices(double *a, double *b, int n) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            a[i * n + j] = (double)((i * 131 + j * 17) % 100) / 10.0;
            b[i * n + j] = (double)((i * 29 + j * 97) % 100) / 10.0;
        }
    }
}

/* 1. Naive i-j-k: poor cache locality when reading B column-by-column. */
static void matmul_naive(const double *a, const double *b, double *c, int n) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            double sum = 0.0;
            for (int k = 0; k < n; k++) {
                sum += a[i * n + k] * b[k * n + j];
            }
            c[i * n + j] = sum;
        }
    }
}

/* 2. Reordered i-k-j: sequential access to both B and C, enables SIMD. */
static void matmul_ikj(const double *a, const double *b, double *c, int n) {
    memset(c, 0, (size_t)n * (size_t)n * sizeof(double));
    for (int i = 0; i < n; i++) {
        for (int k = 0; k < n; k++) {
            double aik = a[i * n + k];
            const double *bk = &b[k * n];
            double *ci = &c[i * n];
            for (int j = 0; j < n; j++) {
                ci[j] += aik * bk[j];
            }
        }
    }
}

/* 3. Tiled (blocked) i-k-j: keeps active sub-matrices in L1/L2 cache. */
static void matmul_tiled(const double *a, const double *b, double *c, int n, int block) {
    memset(c, 0, (size_t)n * (size_t)n * sizeof(double));
    for (int ii = 0; ii < n; ii += block) {
        int i_end = min_int(ii + block, n);
        for (int kk = 0; kk < n; kk += block) {
            int k_end = min_int(kk + block, n);
            for (int jj = 0; jj < n; jj += block) {
                int j_end = min_int(jj + block, n);
                for (int i = ii; i < i_end; i++) {
                    double *ci = &c[i * n];
                    for (int k = kk; k < k_end; k++) {
                        double aik = a[i * n + k];
                        const double *bk = &b[k * n];
                        for (int j = jj; j < j_end; j++) {
                            ci[j] += aik * bk[j];
                        }
                    }
                }
            }
        }
    }
}

static double checksum(const double *c, int n) {
    double sum = 0.0;
    size_t total = (size_t)n * (size_t)n;
    for (size_t i = 0; i < total; i++) {
        sum += c[i];
    }
    return sum;
}

int main(int argc, char **argv) {
    const char *mode = (argc > 1) ? argv[1] : "naive";
    int n = (argc > 2) ? atoi(argv[2]) : 1024;
    int block = (argc > 3) ? atoi(argv[3]) : 64;

    if (n <= 0 || block <= 0) {
        fprintf(stderr, "Usage: %s [naive|ikj|tiled] [N] [block_size]\n", argv[0]);
        return 1;
    }

    size_t count = (size_t)n * (size_t)n;
    double *a = (double *)malloc(count * sizeof(double));
    double *b = (double *)malloc(count * sizeof(double));
    double *c = (double *)malloc(count * sizeof(double));
    if (!a || !b || !c) {
        fprintf(stderr, "Memory allocation failed for N=%d\n", n);
        free(a);
        free(b);
        free(c);
        return 1;
    }

    init_matrices(a, b, n);

    double start = now_seconds();
    if (strcmp(mode, "naive") == 0) {
        matmul_naive(a, b, c, n);
    } else if (strcmp(mode, "ikj") == 0) {
        matmul_ikj(a, b, c, n);
    } else if (strcmp(mode, "tiled") == 0) {
        matmul_tiled(a, b, c, n, block);
    } else {
        fprintf(stderr, "Unknown mode '%s'. Use: naive, ikj, or tiled\n", mode);
        free(a);
        free(b);
        free(c);
        return 1;
    }
    double elapsed = now_seconds() - start;

    double gflops = (2.0 * (double)n * (double)n * (double)n) / elapsed / 1e9;
    double chk = checksum(c, n);

    printf("lang=c mode=%s n=%d block=%d time_ms=%.2f gflops=%.2f checksum=%.2f\n",
           mode, n, block, elapsed * 1000.0, gflops, chk);

    free(a);
    free(b);
    free(c);
    return 0;
}

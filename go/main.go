package main

import (
	"flag"
	"fmt"
	"os"
	"runtime/pprof"
	"time"
)

func initMatrices(a, b []float64, n int) {
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			a[i*n+j] = float64((i*131+j*17)%100) / 10.0
			b[i*n+j] = float64((i*29+j*97)%100) / 10.0
		}
	}
}

// 1. Naive i-j-k: poor cache locality when reading B column-by-column.
func matmulNaive(a, b, c []float64, n int) {
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			sum := 0.0
			for k := 0; k < n; k++ {
				sum += a[i*n+k] * b[k*n+j]
			}
			c[i*n+j] = sum
		}
	}
}

// 2. Reordered i-k-j: sequential access to both B and C.
func matmulIKJ(a, b, c []float64, n int) {
	clear(c)
	for i := 0; i < n; i++ {
		ci := c[i*n : i*n+n]
		for k := 0; k < n; k++ {
			aik := a[i*n+k]
			bk := b[k*n : k*n+n]
			for j := 0; j < n; j++ {
				ci[j] += aik * bk[j]
			}
		}
	}
}

// 3. Tiled (blocked) i-k-j: keeps active sub-matrices in L1/L2 cache.
func matmulTiled(a, b, c []float64, n, block int) {
	clear(c)
	for ii := 0; ii < n; ii += block {
		iEnd := min(ii+block, n)
		for kk := 0; kk < n; kk += block {
			kEnd := min(kk+block, n)
			for jj := 0; jj < n; jj += block {
				jEnd := min(jj+block, n)
				for i := ii; i < iEnd; i++ {
					ci := c[i*n : i*n+n]
					for k := kk; k < kEnd; k++ {
						aik := a[i*n+k]
						bk := b[k*n : k*n+n]
						for j := jj; j < jEnd; j++ {
							ci[j] += aik * bk[j]
						}
					}
				}
			}
		}
	}
}

func checksum(c []float64) float64 {
	sum := 0.0
	for _, v := range c {
		sum += v
	}
	return sum
}

func main() {
	mode := flag.String("mode", "naive", "Algorithm mode: naive, ikj, or tiled")
	n := flag.Int("n", 1024, "Matrix dimension N (NxN)")
	block := flag.Int("block", 64, "Block size for tiled mode")
	cpuprofile := flag.String("cpuprofile", "", "Optional path to write a Go CPU profile (for go tool pprof)")
	flag.Parse()

	if *n <= 0 || *block <= 0 {
		fmt.Fprintln(os.Stderr, "n and block must be positive integers")
		os.Exit(1)
	}

	if *cpuprofile != "" {
		f, err := os.Create(*cpuprofile)
		if err != nil {
			fmt.Fprintf(os.Stderr, "could not create CPU profile: %v\n", err)
			os.Exit(1)
		}
		defer f.Close()
		if err := pprof.StartCPUProfile(f); err != nil {
			fmt.Fprintf(os.Stderr, "could not start CPU profile: %v\n", err)
			os.Exit(1)
		}
		defer pprof.StopCPUProfile()
	}

	count := (*n) * (*n)
	a := make([]float64, count)
	b := make([]float64, count)
	c := make([]float64, count)
	initMatrices(a, b, *n)

	start := time.Now()
	switch *mode {
	case "naive":
		matmulNaive(a, b, c, *n)
	case "ikj":
		matmulIKJ(a, b, c, *n)
	case "tiled":
		matmulTiled(a, b, c, *n, *block)
	default:
		fmt.Fprintf(os.Stderr, "Unknown mode %q. Use: naive, ikj, or tiled\n", *mode)
		os.Exit(1)
	}
	elapsed := time.Since(start).Seconds()

	gflops := (2.0 * float64(*n) * float64(*n) * float64(*n)) / elapsed / 1e9
	chk := checksum(c)

	fmt.Printf("lang=go mode=%s n=%d block=%d time_ms=%.2f gflops=%.2f checksum=%.2f\n",
		*mode, *n, *block, elapsed*1000.0, gflops, chk)
}

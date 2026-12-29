use std::env;
use std::time::Instant;

fn init_matrices(a: &mut [f64], b: &mut [f64], n: usize) {
    for i in 0..n {
        for j in 0..n {
            a[i * n + j] = ((i * 131 + j * 17) % 100) as f64 / 10.0;
            b[i * n + j] = ((i * 29 + j * 97) % 100) as f64 / 10.0;
        }
    }
}

/// 1. Naive i-j-k: poor cache locality when reading B column-by-column.
fn matmul_naive(a: &[f64], b: &[f64], c: &mut [f64], n: usize) {
    for i in 0..n {
        for j in 0..n {
            let mut sum = 0.0;
            for k in 0..n {
                sum += a[i * n + k] * b[k * n + j];
            }
            c[i * n + j] = sum;
        }
    }
}

/// 2. Reordered i-k-j: sequential access to both B and C, enables SIMD.
fn matmul_ikj(a: &[f64], b: &[f64], c: &mut [f64], n: usize) {
    c.fill(0.0);
    for i in 0..n {
        let ci = &mut c[i * n..i * n + n];
        for k in 0..n {
            let aik = a[i * n + k];
            let bk = &b[k * n..k * n + n];
            for j in 0..n {
                ci[j] += aik * bk[j];
            }
        }
    }
}

/// 3. Tiled (blocked) i-k-j: keeps active sub-matrices in L1/L2 cache.
fn matmul_tiled(a: &[f64], b: &[f64], c: &mut [f64], n: usize, block: usize) {
    c.fill(0.0);
    for ii in (0..n).step_by(block) {
        let i_end = (ii + block).min(n);
        for kk in (0..n).step_by(block) {
            let k_end = (kk + block).min(n);
            for jj in (0..n).step_by(block) {
                let j_end = (jj + block).min(n);
                for i in ii..i_end {
                    let ci = &mut c[i * n..i * n + n];
                    for k in kk..k_end {
                        let aik = a[i * n + k];
                        let bk = &b[k * n..k * n + n];
                        for j in jj..j_end {
                            ci[j] += aik * bk[j];
                        }
                    }
                }
            }
        }
    }
}

fn checksum(c: &[f64]) -> f64 {
    c.iter().sum()
}

fn main() {
    let args: Vec<String> = env::args().collect();
    let mode = args.get(1).map(String::as_str).unwrap_or("naive");
    let n: usize = args.get(2).and_then(|s| s.parse().ok()).unwrap_or(1024);
    let block: usize = args.get(3).and_then(|s| s.parse().ok()).unwrap_or(64);

    if n == 0 || block == 0 {
        eprintln!("Usage: {} [naive|ikj|tiled] [N] [block_size]", args[0]);
        std::process::exit(1);
    }

    let count = n * n;
    let mut a = vec![0.0_f64; count];
    let mut b = vec![0.0_f64; count];
    let mut c = vec![0.0_f64; count];
    init_matrices(&mut a, &mut b, n);

    let start = Instant::now();
    match mode {
        "naive" => matmul_naive(&a, &b, &mut c, n),
        "ikj" => matmul_ikj(&a, &b, &mut c, n),
        "tiled" => matmul_tiled(&a, &b, &mut c, n, block),
        _ => {
            eprintln!("Unknown mode '{}'. Use: naive, ikj, or tiled", mode);
            std::process::exit(1);
        }
    }
    let elapsed = start.elapsed().as_secs_f64();

    let gflops = (2.0 * n as f64 * n as f64 * n as f64) / elapsed / 1e9;
    let chk = checksum(&c);

    println!(
        "lang=rust mode={} n={} block={} time_ms={:.2} gflops={:.2} checksum={:.2}",
        mode,
        n,
        block,
        elapsed * 1000.0,
        gflops,
        chk
    );
}

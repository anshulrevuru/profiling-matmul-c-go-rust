# Matrix Multiplication Profiling Lab (C vs. Go vs. Rust)

This project implements the exact same dense `N × N` matrix multiplication (`float64` / `double` / `f64`, flat row-major layout) in **C**, **Go**, and **Rust** with three progressively optimized loop orders:

| Mode | Loop order | What it demonstrates |
| :--- | :--- | :--- |
| `naive` | `i → j → k` | Reads matrix `B` column-by-column → heavy CPU cache misses |
| `ikj` | `i → k → j` | Sequential reads/writes on `B` and `C` → cache-friendly + auto-vectorization (SIMD) |
| `tiled` | blocked `i-k-j` | Keeps active sub-matrices in L1/L2 cache (default block size `64`) |

Every program prints:
- `time_ms`: Multiplication time only (excludes allocation and init)
- `gflops`: Throughput computed as `(2 × N³) / seconds / 1e9`
- `checksum`: Sum of all elements in `C` (prevents dead-code elimination and verifies all 3 languages agree)

## 1. Install Toolchains (Windows)

Run in PowerShell, then open a new terminal so `PATH` updates:

```powershell
# Go
winget install GoLang.Go

# Rust (rustup + cargo)
winget install Rustlang.Rustup

# C (LLVM/Clang or WinLibs GCC)
winget install BrechtSanders.WinLibs.POSIX.UCRT
```

## 2. Run All Benchmarks Side by Side

```powershell
.\bench.ps1 -N 1024 -Block 64
```

Try `-N 2048` once you're comfortable (note: `naive` gets ~8× slower when `N` doubles).

## 3. Profile Each Language

### Go (built-in `pprof`)
```powershell
cd go
go build -o ..\build\matmul_go.exe .
..\build\matmul_go.exe -mode naive -n 1024 -cpuprofile ..\build\go_naive.prof
go tool pprof -http=:8080 ..\build\go_naive.prof
```
Open the flame graph view in your browser, then repeat with `-mode ikj` and `-mode tiled` and compare.

### C & Rust (sampling profiler: `samply` or `cargo-flamegraph`)
On Windows, [`samply`](https://github.com/mstange/samply) gives an interactive Firefox Profiler flame graph for native binaries (C and Rust):
```powershell
cargo install samply

# Profile C
samply record .\build\matmul_c.exe naive 1024

# Profile Rust (release build already has debug = true for symbol names)
samply record .\rust\target\release\matmul.exe naive 1024
```

### Bonus: Inspect Generated Assembly (SIMD Check)
* **C (GCC):** `gcc -O3 -march=native -S -o matmul.s c\matmul.c` — look for `vfmadd` / `vmulpd` (AVX2) in `matmul_ikj`.
* **Rust:** `cargo rustc --release -- --emit=asm` or install `cargo-show-asm`.
* **Go:** `go build -gcflags="-m -S" . 2>&1 | Select-String "matmulIKJ"` — notice bounds checks and register usage.

## 4. Suggested Experiments
1. Compare `naive` vs. `ikj` at `N=1024` — measure the speedup just from changing loop order.
2. Sweep `-Block` in `tiled` mode (`16`, `32`, `64`, `128`, `256`) at `N=2048` to find your CPU's L1/L2 sweet spot.
3. Compile C with `-O0` vs. `-O2` vs. `-O3 -march=native` to see how much work the compiler does.

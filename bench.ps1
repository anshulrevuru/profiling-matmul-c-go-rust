param(
    [int]$N = 1024,
    [int]$Block = 64,
    [string[]]$Modes = @("naive", "ikj", "tiled")
)

$ErrorActionPreference = "Stop"
$Root = $PSScriptRoot
$OutDir = Join-Path $Root "build"
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

Write-Host "=== Matrix Multiplication Benchmark (N=$N, block=$Block) ===" -ForegroundColor Cyan

# --- C ---
$cExe = Join-Path $OutDir "matmul_c.exe"
$gcc = Get-Command gcc -ErrorAction SilentlyContinue
$clang = Get-Command clang -ErrorAction SilentlyContinue
if ($gcc) {
    Write-Host "`n[C] Building with gcc -O3 -march=native -g..." -ForegroundColor Yellow
    & gcc -O3 -march=native -g -o $cExe (Join-Path $Root "c\matmul.c")
    foreach ($m in $Modes) { & $cExe $m $N $Block }
} elseif ($clang) {
    Write-Host "`n[C] Building with clang -O3 -march=native -g..." -ForegroundColor Yellow
    & clang -O3 -march=native -g -o $cExe (Join-Path $Root "c\matmul.c")
    foreach ($m in $Modes) { & $cExe $m $N $Block }
} else {
    Write-Host "`n[C] Skipped (gcc/clang not found on PATH)." -ForegroundColor DarkGray
}

# --- Go ---
$go = Get-Command go -ErrorAction SilentlyContinue
if ($go) {
    $goExe = Join-Path $OutDir "matmul_go.exe"
    Write-Host "`n[Go] Building..." -ForegroundColor Yellow
    Push-Location (Join-Path $Root "go")
    try {
        & go build -o $goExe .
    } finally {
        Pop-Location
    }
    foreach ($m in $Modes) { & $goExe -mode $m -n $N -block $Block }
} else {
    Write-Host "`n[Go] Skipped (go not found on PATH)." -ForegroundColor DarkGray
}

# --- Rust ---
$cargo = Get-Command cargo -ErrorAction SilentlyContinue
if ($cargo) {
    Write-Host "`n[Rust] Building --release..." -ForegroundColor Yellow
    Push-Location (Join-Path $Root "rust")
    try {
        & cargo build --release
        $rustExe = Join-Path $Root "rust\target\release\matmul.exe"
    } finally {
        Pop-Location
    }
    foreach ($m in $Modes) { & $rustExe $m $N $Block }
} else {
    Write-Host "`n[Rust] Skipped (cargo not found on PATH)." -ForegroundColor DarkGray
}

Write-Host "`nDone. Verify that all checksums match across languages and modes." -ForegroundColor Green

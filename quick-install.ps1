# Claude Skills Bundle — one-liner installer for Windows
# Usage:
#   iwr -useb https://raw.githubusercontent.com/youdovhan/claude-skills-bundle/main/quick-install.ps1 | iex

$ErrorActionPreference = "Stop"

$Repo = "https://github.com/youdovhan/claude-skills-bundle.git"
$Target = Join-Path $env:USERPROFILE ".claude\skills"
$Tmp = Join-Path $env:TEMP ("claude-skills-bundle-" + [guid]::NewGuid().ToString("N").Substring(0,8))

Write-Host ""
Write-Host "=== Claude Skills Bundle Installer ===" -ForegroundColor Cyan
Write-Host ""

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host "[ERROR] git is required. Install: https://git-scm.com/download/win" -ForegroundColor Red
    exit 1
}

Write-Host "[*] Cloning bundle..."
git clone --depth 1 $Repo "$Tmp\bundle" 2>&1 | Out-Null

if (-not (Test-Path $Target)) {
    New-Item -ItemType Directory -Force -Path $Target | Out-Null
}

$installed = 0
$skipped = 0

Get-ChildItem -Path "$Tmp\bundle\skills" -Directory | ForEach-Object {
    $name = $_.Name
    $dest = Join-Path $Target $name

    if (Test-Path $dest) {
        Write-Host "[=] $name  (exists, skipping)" -ForegroundColor Yellow
        $skipped++
    } else {
        Copy-Item -Path $_.FullName -Destination $dest -Recurse -Force
        Write-Host "[+] $name" -ForegroundColor Green
        $installed++
    }
}

Remove-Item -Path $Tmp -Recurse -Force -ErrorAction SilentlyContinue

Write-Host ""
Write-Host "Done. Installed: $installed  |  Skipped: $skipped" -ForegroundColor Cyan
Write-Host "Target: $Target"
Write-Host "Restart Claude Code to load skills."
Write-Host ""

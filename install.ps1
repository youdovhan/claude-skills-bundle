# Claude Skills Bundle — Windows installer
# Usage: Right-click -> Run with PowerShell  (or)  pwsh -ExecutionPolicy Bypass -File install.ps1

$ErrorActionPreference = "Stop"

$bundleRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$sourceSkills = Join-Path $bundleRoot "skills"
$targetSkills = Join-Path $env:USERPROFILE ".claude\skills"

Write-Host ""
Write-Host "=== Claude Skills Bundle Installer ===" -ForegroundColor Cyan
Write-Host ""

if (-not (Test-Path $sourceSkills)) {
    Write-Host "[ERROR] skills/ folder not found next to install.ps1" -ForegroundColor Red
    exit 1
}

if (-not (Test-Path $targetSkills)) {
    New-Item -ItemType Directory -Force -Path $targetSkills | Out-Null
    Write-Host "[+] Created $targetSkills" -ForegroundColor Green
}

$installed = 0
$skipped = 0

Get-ChildItem -Path $sourceSkills -Directory | ForEach-Object {
    $name = $_.Name
    $dest = Join-Path $targetSkills $name

    if (Test-Path $dest) {
        Write-Host "[=] $name  (already exists, skipping — delete it first to reinstall)" -ForegroundColor Yellow
        $skipped++
    } else {
        Copy-Item -Path $_.FullName -Destination $dest -Recurse -Force
        Write-Host "[+] $name" -ForegroundColor Green
        $installed++
    }
}

Write-Host ""
Write-Host "Done. Installed: $installed  |  Skipped: $skipped" -ForegroundColor Cyan
Write-Host "Restart Claude Code so skills are picked up."
Write-Host ""

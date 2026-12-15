# Absolute axiom-free build + audit for FactHashLean
$ErrorActionPreference = "Stop"
$env:Path = "$env:USERPROFILE\.elan\bin;" + $env:Path
Set-Location $PSScriptRoot
Write-Host "=== lake build ==="
lake build
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Host "=== axiom audit (zero axioms required) ==="
lake env lean Axioms.lean
exit $LASTEXITCODE

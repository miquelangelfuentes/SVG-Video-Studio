[CmdletBinding()]
param([string]$Python = 'python', [switch]$SkipBrowserDownload)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
function Invoke-Checked {
    param([string]$Exe, [string[]]$Arguments)
    & $Exe @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$Exe failed (exit $LASTEXITCODE)" }
}
foreach ($tool in @($Python, 'node', 'ffmpeg', 'ffprobe')) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) { throw "Missing $tool. See docs/WINDOWS.md." }
}
Invoke-Checked $Python @('-c', 'import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)')
Invoke-Checked 'node' @('-e', 'if (+process.versions.node.split(String.fromCharCode(46))[0] < 22) process.exit(1)')
$venvPython = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $venvPython -PathType Leaf)) {
    Invoke-Checked $Python @('-m', 'venv', '.venv')
}
Invoke-Checked $venvPython @('-m', 'pip', 'install', '-r', 'requirements.txt')
Invoke-Checked $venvPython @('-m', 'pip', 'check')
if (-not $SkipBrowserDownload -and -not $env:CHROMIUM_PATH) {
    Invoke-Checked $venvPython @('-m', 'playwright', 'install', 'chromium')
}
Invoke-Checked $venvPython @('local_integration.py', '--diagnostics-only')
Write-Host 'Setup diagnostics passed. Run .\.venv\Scripts\python.exe local_integration.py for the local acceptance test.'

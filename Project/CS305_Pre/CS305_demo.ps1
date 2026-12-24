# Run the repository's real demonstration without overwriting the reference trace.
param([string]$PythonPath = $env:CS305_RUNTIME_PYTHON)
$ErrorActionPreference = 'Stop'
$project = Split-Path -Parent $PSScriptRoot
$repo = Join-Path $project 'sustech-cs305-f26-project-starter'
if (-not (Test-Path -LiteralPath "$repo/runtime/verify_project.py")) {
    throw 'Keep this file in CS305_Pre next to the project repository.'
}
$candidates = @($PythonPath)
$candidates += Get-Command -Name python3, python -CommandType Application -All -ErrorAction SilentlyContinue |
    Where-Object { $_.Source -notlike '*\Microsoft\WindowsApps\*' } |
    ForEach-Object { $_.Source }
$candidates += 'C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt\dependencies\python\python.exe'
$interpreter = $null
foreach ($item in $candidates) {
    if ($item -and (Test-Path -LiteralPath $item -PathType Leaf)) {
        & $item -B -c 'import sys; sys.exit(int(sys.version_info < (3, 11)))'
        if ($LASTEXITCODE -eq 0) { $interpreter = $item; break }
    }
}
if (-not $interpreter) { throw 'Pass -PythonPath with the path to Python 3.11 or later.' }
$envBackup = $env:PYTHONDONTWRITEBYTECODE
Push-Location -LiteralPath $repo
try {
    $env:PYTHONDONTWRITEBYTECODE = '1'
    Write-Output 'Running a local download with one corrupted response...'
    @"
from runtime.verify_project import corrupt_demo
result = corrupt_demo()
for row in result["events"]:
    print(row["event"].ljust(20), "  ".join(f"{k}={v}" for k,v in row.items() if k!="event"))
print("New chunk requests to the quarantined server:",result["chunk_requests_after_quarantine"])
print("Final file matches the trusted manifest:",result["final_digest_matches"])
if result["chunk_requests_after_quarantine"] or not result["final_digest_matches"]:
    raise SystemExit("Recovery check failed.")
"@ | & $interpreter -B -
    if ($LASTEXITCODE -ne 0) { throw 'The local demonstration failed.' }
} finally {
    Pop-Location
    $env:PYTHONDONTWRITEBYTECODE = $envBackup
}

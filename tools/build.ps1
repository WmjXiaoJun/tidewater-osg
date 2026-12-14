# Build osgVerse_Tidewater and sync runtime shaders.
# Serializes builds with a directory lock under tmp/ so parallel agents do not race MSBuild.
#
#   pwsh -ExecutionPolicy Bypass -File tools/build.ps1
#   pwsh -ExecutionPolicy Bypass -File tools/build.ps1 -Target osgVerse_Tidewater -SyncOnly
param(
    [string] $Target = 'osgVerse_Tidewater',
    [switch] $SyncOnly,
    [switch] $Quiet
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$lock = Join-Path $root 'tmp\build.lock'
$waited = 0
while ($true) {
    try {
        New-Item -ItemType Directory -Path $lock -ErrorAction Stop | Out-Null
        Set-Content -Path (Join-Path $lock 'owner') -Value "$PID build $(Get-Date -Format o)" -ErrorAction SilentlyContinue
        break
    } catch {
        # Stale-lock recovery: the lock is a directory, so a killed process can leave it behind.
        # If the recorded owner PID is dead -- or an owner-less lock is older than 4 min with no
        # build/demo process running -- drop it and retry instead of blocking every agent.
        $ownerFile = Join-Path $lock 'owner'
        $stale = $false
        if (Test-Path $ownerFile) {
            $parts = (Get-Content $ownerFile -ErrorAction SilentlyContinue -TotalCount 1) -split ' '
            $opid = 0
            if ($parts.Count -ge 1 -and [int]::TryParse($parts[0], [ref]$opid)) {
                if (-not (Get-Process -Id $opid -ErrorAction SilentlyContinue)) { $stale = $true }
            }
        } elseif (Test-Path $lock) {
            $age = ((Get-Date) - (Get-Item $lock).LastWriteTime).TotalSeconds
            $busy = Get-Process msbuild,cl,link,osgVerse_Tidewater -ErrorAction SilentlyContinue
            if ($age -gt 240 -and -not $busy) { $stale = $true }
        }
        if ($stale) {
            Remove-Item $lock -Recurse -Force -ErrorAction SilentlyContinue
            continue
        }
        if ($waited -ge 900) { throw 'timed out waiting for build lock' }
        Start-Sleep -Seconds 5
        $waited += 5
    }
}
try {
    $syncShaders = {
        $src = Join-Path $root 'osgverse\assets\shaders\tidewater'
        $dst = Join-Path $root 'build\verse\shaders\tidewater'
        if (Test-Path $src) {
            New-Item -ItemType Directory -Force -Path $dst | Out-Null
            Copy-Item (Join-Path $src '*') $dst -Force
        }
    }
    & $syncShaders
    if (-not $SyncOnly) {
        $out = & cmake --build (Join-Path $root 'build\verse') --config Release --target $Target 2>&1
        $code = $LASTEXITCODE
        $tail = $out | Select-Object -Last 8
        if (-not $Quiet) { $tail | ForEach-Object { Write-Output $_ } }
        if ($code -ne 0) { Write-Output "BUILD FAILED ($code)"; exit $code }
        $exe = Join-Path $root 'build\verse\bin\osgVerse_Tidewater.exe'
        if (Test-Path $exe) {
            $fi = Get-Item $exe
            Write-Output ("BUILD OK  exe={0}  {1}  {2}" -f $fi.Length, $fi.LastWriteTime, $exe)
        } else {
            Write-Output 'BUILD OK (target exe not found?)'
        }
    } else {
        Write-Output 'SHADERS SYNCED'
    }
} finally {
    Remove-Item $lock -Recurse -Force -ErrorAction SilentlyContinue
}

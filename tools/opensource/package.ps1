# Package the Tidewater port (replica part only) into dist/tidewater-osg for the public GitHub repo.
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools/opensource/package.ps1
# Since upstream merged PR #36 and reorganized the demo as applications/game_tidewater, the GitHub
# repo mirrors that layout (an overlay to drop onto an osgVerse master worktree); since Wave 17 the local repo itself is also upstream-root-layout.
# Copies: applications/game_tidewater, assets/shaders/tidewater, tools, docs/fidelity, READMEs/NOTICE/plan,
# run_tidewater.ps1. Excludes: reference/, runtime assets/, build/, tmp/, refshots/, engine, binaries.
param([string]$Out = 'dist/tidewater-osg')
$ErrorActionPreference = 'Stop'
Set-Location (Join-Path $PSScriptRoot '..\..')
if (Test-Path $Out) { Remove-Item $Out -Recurse -Force }
New-Item -ItemType Directory -Force -Path $Out | Out-Null
function Copy-Tree([string]$src, [string]$dst, [scriptblock]$filter) {
    if (-not (Test-Path $src)) { return }
    $base = (Resolve-Path $src).Path
    Get-ChildItem $src -Recurse -File | ForEach-Object {
        $rel = $_.FullName.Substring($base.Length).TrimStart('\','/')
        if ($filter -and -not (& $filter $_ $rel)) { return }
        $to = Join-Path (Join-Path $Out $dst) $rel
        New-Item -ItemType Directory -Force -Path (Split-Path $to -Parent) | Out-Null
        Copy-Item $_.FullName $to -Force
    }
}
foreach ($f in 'README.md','README.en.md','LICENSE','NOTICE.md','RUN.md','TIDEWATER_FIDELITY_PLAN.md','run_tidewater.ps1') {
    if (Test-Path $f) { Copy-Item $f (Join-Path $Out $f) -Force }
}
Copy-Tree 'applications/game_tidewater' 'applications/game_tidewater' {
    param($f, $rel)
    if ($rel -match '^assets[\\/]') { return ($rel -match '^assets[\\/](MANIFEST\.md|\.gitignore|clouds[\\/]README\.md)$') }
    if ($f.Extension -in '.obj','.exe','.pdb','.ilk','.lib','.dll','.exp','.bmp','.log','.bin') { return $false }
    if ($rel -match '\.(obj|exe|pdb)$') { return $false }
    return $true
}
Copy-Tree 'assets/shaders/tidewater' 'assets/shaders/tidewater' $null
Copy-Tree 'tools' 'tools' { param($f, $rel) if ($rel -match '^(tmp|__pycache__)[\\/]') { return $false }; return $true }
Copy-Tree 'docs/fidelity' 'docs/fidelity' $null
$ignore = @(
    'build/','tmp/','gen_cache/','OpenSceneGraph/','reference/','dist/',
    'applications/game_tidewater/assets/audio/','applications/game_tidewater/assets/props/',
    'applications/game_tidewater/assets/village/','applications/game_tidewater/assets/terrain/',
    'applications/game_tidewater/assets/ui/','applications/game_tidewater/assets/whale/',
    'applications/game_tidewater/assets/clouds/*.raw','applications/game_tidewater/assets/tidewater/',
    '*.bmp','*.log','*.exe','*.pdb','*.ilk','*.lib','*.dll'
)
Set-Content (Join-Path $Out '.gitignore') -Value $ignore -Encoding UTF8
$files = Get-ChildItem $Out -Recurse -File | Measure-Object Length -Sum
Write-Output ("PACKAGED {0}: {1} files, {2} MB" -f $Out, $files.Count, [math]::Round($files.Sum/1MB,1))


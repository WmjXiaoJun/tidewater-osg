# Package the Tidewater port (replica part only) into dist/tidewater-osg for the public GitHub repo.
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools/opensource/package.ps1
# Copies: app sources (no assets/binaries), shaders, tools, docs (reports + media/screenshots + videos),
# README/LICENSE/NOTICE/plan. Excludes: reference/, assets/, build/, tmp/, refshots/, engine, binaries.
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
foreach ($f in 'README.md','README.en.md','LICENSE','NOTICE.md','TIDEWATER_FIDELITY_PLAN.md') {
    if (Test-Path $f) { Copy-Item $f (Join-Path $Out $f) -Force }
}
Copy-Tree 'osgverse/applications/tidewater_demo' 'osgverse/applications/tidewater_demo' {
    param($f, $rel)
    if ($rel -match '^assets[\\/]') { return ($rel -match '^assets[\\/](MANIFEST\.md|\.gitignore|clouds[\\/]README\.md)$') }
    if ($f.Extension -in '.obj','.exe','.pdb','.ilk','.lib','.dll','.exp','.bmp','.log') { return $false }
    return $true
}
Copy-Tree 'osgverse/assets/shaders/tidewater' 'osgverse/assets/shaders/tidewater' $null
Copy-Tree 'tools' 'tools' { param($f, $rel) if ($rel -match '^(tmp|__pycache__)[\\/]') { return $false }; return $true }
Copy-Tree 'docs/fidelity' 'docs/fidelity' $null
if (Test-Path 'run_tidewater.ps1') { Copy-Item 'run_tidewater.ps1' (Join-Path $Out 'run_tidewater.ps1') -Force }
$ignore = @(
    'build/','tmp/','gen_cache/','OpenSceneGraph/','reference/','dist/',
    'osgverse/applications/tidewater_demo/assets/',
    '*.bmp','*.log','*.obj','*.exe','*.pdb','*.ilk','*.lib','*.dll'
)
Set-Content (Join-Path $Out '.gitignore') -Value $ignore -Encoding UTF8
$files = Get-ChildItem $Out -Recurse -File | Measure-Object Length -Sum
Write-Output ("PACKAGED {0}: {1} files, {2} MB" -f $Out, $files.Count, [math]::Round($files.Sum/1MB,1))


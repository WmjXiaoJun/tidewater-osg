# Launch osgVerse_Tidewater from the source build (no install step needed).
# Usage:  .\run_tidewater.ps1 [--shot D:\tmp\frame.bmp] [-Res 1600x900]
param(
    [Parameter(ValueFromRemainingArguments = $true)] [string[]] $ExtraArgs,
    [string] $Res = '1280x720'
)
$root = $PSScriptRoot

# OSG DLLs first, then the osgVerse build output (the exe looks for ../shaders next to bin/).
$env:PATH = "$root\build\verse\bin;$root\build\sdk\bin;" + $env:PATH
$env:OSG_LIBRARY_PATH = "$root\build\sdk\bin\osgPlugins-3.6.5"

# The demo reads its runtime assets from TW_ASSET_DIR (patched in this checkout).
# The 226.7 MB baked set is NOT in git -- see applications/tidewater_demo/assets/MANIFEST.md.
$env:TW_ASSET_DIR = "$root\osgverse\applications\tidewater_demo\assets"
$env:TW_RES = $Res

# Useful switches:
#   TW_MSAA=0          disable multisampling (diagnostics)
#   TW_SNAPMAIN=1      --shot captures the main camera HDR target instead of the composite pass
#   TW_DBG=1           flat magenta debug shaders
#   TW_ONLY=ocean|sky  render a single layer

Set-Location "$root\build\verse\bin"
& ".\osgVerse_Tidewater.exe" @ExtraArgs

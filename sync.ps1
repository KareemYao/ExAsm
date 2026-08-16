# Install ExAsm vim files into the user vim runtime.
# Windows defaults to $HOME\vimfiles. Override with $env:VIMDIR.
$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $MyInvocation.MyCommand.Path
$vimdir = if ($env:VIMDIR) { $env:VIMDIR } else { Join-Path $HOME "vimfiles" }
foreach ($rel in @("syntax", "after\syntax", "ftdetect")) {
    $dest = Join-Path $vimdir $rel
    New-Item -ItemType Directory -Force -Path $dest | Out-Null
    Copy-Item -Force (Join-Path $repo "$rel\*") $dest
}
Write-Host "Installed ExAsm vim files to $vimdir"

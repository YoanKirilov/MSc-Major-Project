<# Create a per-user launcher shortcut after the local environment is configured. #>
[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$projectRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$interpreter = Join-Path $projectRoot '.venv\Scripts\pythonw.exe'
$icon = Join-Path $projectRoot 'app\static\favicon.ico'
if (-not (Test-Path -LiteralPath $interpreter -PathType Leaf)) {
    throw 'Complete the initial Python environment setup before creating the shortcut.'
}
$desktopDirectory = [Environment]::GetFolderPath('DesktopDirectory')
if (-not $desktopDirectory -or -not (Test-Path -LiteralPath $desktopDirectory -PathType Container)) {
    throw 'The current user desktop folder could not be found.'
}
$shortcutPath = Join-Path $desktopDirectory 'NetGuard AI.lnk'
$shell = New-Object -ComObject WScript.Shell
$shortcut = $shell.CreateShortcut($shortcutPath)
if (Test-Path -LiteralPath $shortcutPath) {
    if ((Get-Item -LiteralPath $shortcutPath).LinkType -or
        $shortcut.TargetPath -ne $interpreter -or $shortcut.Arguments -ne '-m app.launcher') {
        throw 'An unrelated NetGuard AI shortcut already exists; it was not changed.'
    }
}
$shortcut.TargetPath = $interpreter
$shortcut.Arguments = '-m app.launcher'
$shortcut.WorkingDirectory = $projectRoot
$shortcut.IconLocation = "$icon,0"
$shortcut.Description = 'Open NetGuard AI and its local browser interface'
$shortcut.WindowStyle = 1
$shortcut.Save()
Write-Output "Desktop shortcut ready: $shortcutPath"

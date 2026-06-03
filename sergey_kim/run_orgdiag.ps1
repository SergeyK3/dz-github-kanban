# Запуск orgdiag из любой папки (корень — sergey_kim, где лежит orgdiag/)
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root
& "$Root\colabs\venv\Scripts\python.exe" -m orgdiag @args

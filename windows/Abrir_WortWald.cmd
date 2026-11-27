@echo off
setlocal
cd /d "%~dp0"
powershell.exe -NoProfile -Command "$p=Join-Path (Get-Location) 'wortwald-url.txt'; $s=if(Test-Path $p){(Get-Content -Raw $p).Trim()}else{''}; if(-not $s){$s=Read-Host 'Introduce la URL HTTPS publicada de WortWald (GitHub Pages)'}; $u=$null; if(-not [Uri]::TryCreate($s,[UriKind]::Absolute,[ref]$u) -or $u.Scheme -ne 'https' -or $u.UserInfo){Write-Host 'La URL debe ser HTTPS y no contener credenciales.'; exit 1}; try{Set-Content -Encoding UTF8 -Path $p -Value $u.AbsoluteUri}catch{}; Start-Process $u.AbsoluteUri"
if errorlevel 1 pause
endlocal

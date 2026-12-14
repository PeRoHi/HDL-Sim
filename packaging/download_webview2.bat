@echo off
setlocal EnableExtensions
cd /d "%~dp0"

set "OUT=%~dp0redist\MicrosoftEdgeWebView2Setup.exe"
if not exist "%~dp0redist" mkdir "%~dp0redist"

if exist "%OUT%" (
  echo [HDL-Sim] WebView2 bootstrapper already present: %OUT%
  exit /b 0
)

echo [HDL-Sim] Downloading WebView2 bootstrapper...
curl -L -o "%OUT%" "https://go.microsoft.com/fwlink/p/?LinkId=2124703"
if errorlevel 1 (
  echo Download failed. Open the URL in a browser and save as %OUT%
  echo https://go.microsoft.com/fwlink/p/?LinkId=2124703
  exit /b 1
)

echo Done: %OUT%
exit /b 0

# Run in an x64 Developer PowerShell for Visual Studio with Python 3.13 x64.
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
if (!(Test-Path build/audio/kotiaudio.dll)) {throw 'Run sh build-audio.sh in WSL first'}
$dir = Join-Path $PSScriptRoot ('build/' + [guid]::NewGuid().ToString())
New-Item -ItemType Directory $dir -Force | Out-Null
$runtime = "$dir/runtime.zip"
Invoke-WebRequest -UseBasicParsing https://www.python.org/ftp/python/3.13.12/python-3.13.12-embed-amd64.zip -OutFile $runtime
Expand-Archive $runtime "$dir/app"
if ((Get-AuthenticodeSignature "$dir/app/python.exe").Status -ne 'Valid') {throw 'Python signature check failed'}
py -3.13 -m pip install --only-binary=:all: --no-compile --target "$dir/app" -r requirements.txt
if ($LASTEXITCODE) {throw 'Dependencies failed'}
Copy-Item build/audio/kotiaudio.dll "$dir/app/"
Copy-Item *.sh,ffmpeg-8.0.1.tar.xz $dir
Copy-Item app/* "$dir/app/"
Copy-Item docs $dir -Recurse
Copy-Item LICENSE,LICENSES.txt,LGPL-2.1,LGPL-3,Vianhaku.cmd,README.md,requirements.txt,build.ps1,TESTING.md $dir
Copy-Item LICENSE "$dir/GPL-3"
cl.exe /nologo /O2 /utf-8 /MT app/Kotisoitin.c "/Fo$dir/launcher.obj" "/Fe$dir/Kotisoitin.exe" user32.lib /link /SUBSYSTEM:WINDOWS
if ($LASTEXITCODE) {throw 'Launcher failed'}
Remove-Item $runtime,"$dir/launcher.obj"
Compress-Archive -Path "$dir/*" -DestinationPath "$dir.zip"
Write-Output "$dir.zip"

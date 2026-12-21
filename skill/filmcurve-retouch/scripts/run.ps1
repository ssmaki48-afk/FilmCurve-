param([string]$Root)
$ErrorActionPreference='Stop'
if(!$env:FILMCURVE_HOME){throw "Set FILMCURVE_HOME to a trusted FilmCurve source checkout."}
$engine=(Resolve-Path -LiteralPath $env:FILMCURVE_HOME).Path
$python=Join-Path $engine '.venv/Scripts/python.exe'
if(!(Test-Path -LiteralPath $python)){throw 'Set FILMCURVE_HOME to the trusted FilmCurve source checkout with its Python environment.'}
$python=((Get-Content "$engine/.venv/pyvenv.cfg" | Where-Object {$_ -match '^executable = '} | Select-Object -First 1) -replace '^executable = ','')
$job=($input | Out-String)
$OutputEncoding=[Text.UTF8Encoding]::new($false)
$more=@()
if($Root){$more=@('--root',(Resolve-Path -LiteralPath $Root).Path)}
$job | & $python -I -B -X utf8 -c 'import sys,runpy,os;sys.path.insert(0,os.path.join(sys.argv[1],".venv","Lib","site-packages")); sys.path.insert(0,sys.argv.pop(1));sys.argv.pop(0);runpy.run_path(sys.argv[0],run_name="__main__")' $engine "$PSScriptRoot/retouch.py" @more
if($LASTEXITCODE){throw "FilmCurve job returned $LASTEXITCODE. Check JSON for any partial results."}

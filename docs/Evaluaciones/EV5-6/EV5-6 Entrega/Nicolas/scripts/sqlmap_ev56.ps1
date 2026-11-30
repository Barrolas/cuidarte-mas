param(
  [string]$BaseUrl = $env:CUIDARTE_API_URL,
  [string]$OutDir = "$(Join-Path $PSScriptRoot '..\Evidencias\SQLMap')"
)
if (-not $BaseUrl) { $BaseUrl = 'http://localhost:4444' }
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$OutFile = Join-Path $OutDir 'EV56-12-sqlmap-output.txt'
if (-not (Get-Command sqlmap -ErrorAction SilentlyContinue)) {
  'sqlmap no esta instalado en PATH' | Set-Content -Path $OutFile -Encoding UTF8
  Write-Warning "sqlmap no disponible; se dejo constancia en $OutFile"
  exit 0
}
sqlmap -u "$BaseUrl/autenticacion/login" --data='{"nombre_usuario":"*medico*","password":"*medico*"}' --headers='Content-Type: application/json' --method=POST --batch --level=1 --risk=1 2>&1 | Tee-Object -FilePath $OutFile

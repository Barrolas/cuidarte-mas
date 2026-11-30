# Pipeline EV56: Selenium + evidencias + informe automático
$ErrorActionPreference = "Continue"
$Root = Split-Path $PSScriptRoot -Parent
$Suite = Join-Path $Root "cucumber_suite"
$Evid = Join-Path $Root "Evidencias"

Write-Host "=== EV56 pipeline Nicolás ==="

Push-Location (Join-Path $Suite "..")
$Repo = (Resolve-Path "..\..\..\..\..\..").Path
# Subir a raíz cuidarte-mas (6 niveles desde scripts)
for ($i = 0; $i -lt 6; $i++) { $Repo = Split-Path $Repo -Parent }
Pop-Location

$Repo = "e:\CODE\LEARNING\DUOC - INGENIERIA EN INFORMATICA\Seg. y Calidad del Software\cuidarte-mas"
Set-Location $Repo
docker compose ps 2>$null | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Warning "Docker no responde; intenta docker compose up -d"
}

New-Item -ItemType Directory -Force -Path (Join-Path $Evid "Baseline") | Out-Null

Push-Location $Suite
$env:SELENIUM_HEADLESS = "1"
& .\.venv\Scripts\python.exe -m pytest -v `
  --html=..\Evidencias\Selenium\EV56-11-report.html `
  --self-contained-html
$pytestExit = $LASTEXITCODE
& .\.venv\Scripts\python.exe .\generate_informe.py
Pop-Location

Push-Location (Join-Path $Root "scripts")
.\retest_cp07_api.ps1 *>&1 | Tee-Object (Join-Path $Evid "CP-07\retest-api-output.txt")
$cp07 = $LASTEXITCODE
Pop-Location

if (Get-Command sqlmap -ErrorAction SilentlyContinue) {
    sqlmap -u "http://localhost:4444/autenticacion/login" `
      --data='{"nombre_usuario":"medico","password":"medico"}' `
      --headers="Content-Type: application/json" `
      --method=POST --batch --level=1 --risk=1 `
      2>&1 | Tee-Object (Join-Path $Evid "SQLMap\EV56-12-sqlmap-output.txt")
} else {
    "sqlmap no instalado en PATH" | Out-File (Join-Path $Evid "SQLMap\EV56-12-sqlmap-output.txt")
}

Write-Host "pytest exit: $pytestExit | CP-07 script exit: $cp07"
Write-Host "Revisa: $Evid\Selenium\INFORME_SELENIUM_AUTO.html"
exit $pytestExit
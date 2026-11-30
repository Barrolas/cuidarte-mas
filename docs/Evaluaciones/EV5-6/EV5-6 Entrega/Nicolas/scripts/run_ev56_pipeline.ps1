param(
  [string]$RepoRoot = "$(Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..\..\.."))"
)

$ErrorActionPreference = 'Stop'
$api = 'http://localhost:4444'
$env:CUIDARTE_API_URL = $api
Push-Location $RepoRoot
try {
  npm install --prefix BACKEND
  docker compose build --no-cache cuidarteplus-backend-ev cuidarteplus-frontend-ev
  docker compose up -d --force-recreate cuidarteplus-postgres-ev cuidarteplus-backend-ev cuidarteplus-frontend-ev
  Start-Sleep -Seconds 10
  $env:DATABASE_URL = 'postgres://postgres:postgres@localhost:15442/cuidarteplus'
  node BACKEND/scripts/hash-lab-seeds.js

  # Baseline snapshot
  $baseline = Join-Path $PSScriptRoot '..\Evidencias\Baseline'
  New-Item -ItemType Directory -Force -Path $baseline | Out-Null
  Copy-Item (Join-Path $PSScriptRoot '..\Evidencias\CP-07\retest-api-output.txt') (Join-Path $baseline 'cp07-before-or-current.txt') -ErrorAction SilentlyContinue
  & powershell -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'evidence_grep_secrets.ps1')
  Copy-Item (Join-Path $PSScriptRoot '..\Evidencias\INC-02\grep-after.txt') (Join-Path $baseline 'grep-jwt-after.txt') -Force

  & powershell -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'db_sample_contrasena.ps1')
  & powershell -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'retest_inc_matrix.ps1')

  $cp07Out = Join-Path $PSScriptRoot '..\Evidencias\CP-07\retest-api-output.txt'
  & powershell -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'retest_cp07_api.ps1') *> $cp07Out
  Copy-Item $cp07Out (Join-Path $PSScriptRoot '..\Evidencias\INC-03\retest-output.txt') -Force

  & powershell -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'sqlmap_ev56.ps1')
  & powershell -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'wireshark_ev56_capture.ps1')

  Push-Location (Join-Path $RepoRoot 'docs\Evaluaciones\EV5-6\EV5-6 Entrega\Nicolas\cucumber_suite')
  try {
    $env:SELENIUM_HEADLESS = '1'
    python -m pytest step_defs/ -q
  } finally {
    Pop-Location
  }

  # Lockout al final para no bloquear login de Selenium
  & powershell -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'retest_ev56_10_lockout.ps1')
  docker compose restart cuidarteplus-backend-ev | Out-Null

  python (Join-Path $PSScriptRoot 'sync_evidence_docs.py')
  Write-Host '[OK] Pipeline EV56 completado'
} finally {
  Pop-Location
}

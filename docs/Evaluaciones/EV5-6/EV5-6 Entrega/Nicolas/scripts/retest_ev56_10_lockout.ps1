param(
  [string]$BaseUrl = ${env:CUIDARTE_API_URL},
  [string]$OutDir = "$(Join-Path $PSScriptRoot "..\Evidencias\INC-01")"
)

if (-not $BaseUrl) { $BaseUrl = "http://localhost:4444" }
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$OutFile = Join-Path $OutDir "lockout-output.txt"

$lines = @()
for ($i = 1; $i -le 6; $i++) {
  try {
    $body = @{ nombre_usuario = "medico"; password = "falla-$i" } | ConvertTo-Json
    Invoke-RestMethod -Method POST -Uri "$BaseUrl/autenticacion/login" -Body $body -ContentType "application/json" | Out-Null
    $lines += "[FALLA] intento $i devolvi? 200 y no deb?a"
  } catch {
    $status = $_.Exception.Response.StatusCode.value__
    $lines += "intento $i -> HTTP $status"
  }
}
$lines | Set-Content -Path $OutFile -Encoding UTF8
if (-not ($lines[-1] -match '429')) {
  Write-Error "Lockout no activado. Revisar $OutFile"
  exit 1
}
Write-Host "[OK] Lockout evidenciado en $OutFile"

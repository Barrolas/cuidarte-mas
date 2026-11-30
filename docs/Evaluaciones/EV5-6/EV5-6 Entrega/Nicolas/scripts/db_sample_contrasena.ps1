param(
  [string]$RepoRoot = "$(Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..\..\.."))"
)

$OutDir = Join-Path $PSScriptRoot "..\Evidencias\INC-01"
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$OutFile = Join-Path $OutDir "db-hash-sample.txt"

Push-Location $RepoRoot
try {
  docker compose exec -T cuidarteplus-postgres-ev psql -U postgres -d cuidarteplus -c "SELECT nombre_usuario, LEFT(contrasena, 7) AS prefijo, LENGTH(contrasena) AS largo FROM usuarios ORDER BY id;" | Set-Content -Path $OutFile -Encoding UTF8
  Write-Host "[OK] Evidencia escrita en $OutFile"
} finally {
  Pop-Location
}

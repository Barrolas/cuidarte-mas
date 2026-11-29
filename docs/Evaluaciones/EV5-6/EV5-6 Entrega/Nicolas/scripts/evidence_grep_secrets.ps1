param(
  [string]$RepoRoot = "$(Resolve-Path (Join-Path $PSScriptRoot '..\..\..\..\..\..'))"
)
$OutDir = Join-Path $PSScriptRoot '..\Evidencias\INC-02'
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$OutFile = Join-Path $OutDir 'grep-after.txt'
Push-Location $RepoRoot
try {
  $hits = rg -n "\|\|\s*['\`"]inseguro['\`"]" BACKEND/src
  $lines = @('== JWT fallback hardcode check ==')
  if ($hits) { $lines += $hits } else { $lines += 'No hardcode JWT fallback found in BACKEND/src' }
  $lines | Set-Content -Path $OutFile -Encoding UTF8
  Write-Host "[OK] Evidencia escrita en $OutFile"
} finally {
  Pop-Location
}

param(
  [string]$BaseUrl = ${env:CUIDARTE_API_URL},
  [string]$RepoRoot = "$(Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..\..\.."))"
)

if (-not $BaseUrl) { $BaseUrl = "http://localhost:4444" }
$evidRoot = Join-Path $PSScriptRoot "..\Evidencias"
$results = [ordered]@{}

function Write-CaseFile($relDir, $name, $lines) {
  $dir = Join-Path $evidRoot $relDir
  New-Item -ItemType Directory -Force -Path $dir | Out-Null
  $path = Join-Path $dir $name
  $lines | Set-Content -Path $path -Encoding UTF8
  return $path
}

$loginBody = @{ nombre_usuario = "medico"; password = "medico" } | ConvertTo-Json
$login = Invoke-RestMethod -Method POST -Uri "$BaseUrl/autenticacion/login" -Body $loginBody -ContentType "application/json"
$medicoToken = $login.token
$medicoHeaders = @{ Authorization = "Bearer $medicoToken" }
$adminBody = @{ nombre_usuario = "admin"; password = "admin" } | ConvertTo-Json
$adminLogin = Invoke-RestMethod -Method POST -Uri "$BaseUrl/autenticacion/login" -Body $adminBody -ContentType "application/json"
$adminHeaders = @{ Authorization = "Bearer $($adminLogin.token)" }

# INC-01 / 02
$inc01Lines = @()
try {
  Invoke-RestMethod -Method POST -Uri "$BaseUrl/autenticacion/login" -Body (@{ nombre_usuario = 'medico'; password = 'medico' } | ConvertTo-Json) -ContentType 'application/json' | Out-Null
  $inc01Lines += '[OK] login seed medico -> 200'
} catch {
  $inc01Lines += "[FALLA] login seed medico: $($_.Exception.Message)"
}
try {
  Invoke-RestMethod -Method POST -Uri "$BaseUrl/autenticacion/login" -Body (@{ nombre_usuario = 'medico'; password = 'incorrecta' } | ConvertTo-Json) -ContentType 'application/json' | Out-Null
  $inc01Lines += '[FALLA] login inv?lido respondi? 200'
} catch {
  $inc01Lines += "[OK] login inv?lido -> HTTP $($_.Exception.Response.StatusCode.value__)"
}
Write-CaseFile 'INC-01' 'retest-output.txt' $inc01Lines | Out-Null
$inc01Status = if (($inc01Lines -join ' ') -match '\[FALLA\]') { 'failed' } else { 'passed' }
$results['INC-01'] = @{ status = $inc01Status; evidence = @('Evidencias/INC-01/retest-output.txt', 'Evidencias/INC-01/db-hash-sample.txt') }

Push-Location $RepoRoot
try {
  & powershell -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'evidence_grep_secrets.ps1') | Out-Null
} finally {
  Pop-Location
}
$grepText = Get-Content (Join-Path $evidRoot 'INC-02/grep-after.txt') -Raw
$inc02Status = if ($grepText -match 'process\.env\.JWT_SECRET \|\|') { 'failed' } else { 'passed' }
$results['INC-02'] = @{ status = $inc02Status; evidence = @('Evidencias/INC-02/grep-after.txt') }

# INC-07 roles
$rolesLines = @()
foreach ($case in @(
  @{ name = 'sin token'; headers = @{}; expected = 401 },
  @{ name = 'medico'; headers = $medicoHeaders; expected = 403 },
  @{ name = 'admin'; headers = $adminHeaders; expected = 200 }
)) {
  try {
    $resp = Invoke-WebRequest -Method GET -Uri "$BaseUrl/roles" -Headers $case.headers -UseBasicParsing
    $rolesLines += "$($case.name) -> HTTP $($resp.StatusCode)"
  } catch {
    $rolesLines += "$($case.name) -> HTTP $($_.Exception.Response.StatusCode.value__)"
  }
}
Write-CaseFile 'INC-07' 'retest-output.txt' $rolesLines | Out-Null
$inc07Status = if (($rolesLines[0] -match '401') -and ($rolesLines[1] -match '403') -and ($rolesLines[2] -match '200')) { 'passed' } else { 'failed' }
$results['INC-07'] = @{ status = $inc07Status; evidence = @('Evidencias/INC-07/retest-output.txt') }

# INC-14 audit post
$auditLines = @()
try {
  Invoke-WebRequest -Method POST -Uri "$BaseUrl/auditoria" -Headers $medicoHeaders -ContentType 'application/json' -Body (@{ accion='TEST'; detalles='inventado' } | ConvertTo-Json) -UseBasicParsing | Out-Null
  $auditLines += '[FALLA] medico pudo crear auditor?a arbitraria'
} catch {
  $auditLines += "medico POST /auditoria -> HTTP $($_.Exception.Response.StatusCode.value__)"
}
Write-CaseFile 'INC-14' 'retest-output.txt' $auditLines | Out-Null
$inc14Status = if ($auditLines[-1] -match '403') { 'passed' } else { 'failed' }
$results['INC-14'] = @{ status = $inc14Status; evidence = @('Evidencias/INC-14/retest-output.txt') }

# INC-13 download audit
$docLines = @()
$tempPdf = Join-Path $env:TEMP 'ev56-doc.pdf'
[System.IO.File]::WriteAllBytes($tempPdf, [byte[]](37,80,68,70,45,49,46,52,10,37,69,79,70,10))
$examBody = @{ tipo_examen_medico_id = 1; paciente_id = 1; diagnosis = 'EV56'; observaciones = 'doc audit'; notas = 'auto' } | ConvertTo-Json
$exam = Invoke-RestMethod -Method POST -Uri "$BaseUrl/examenes" -Headers $medicoHeaders -ContentType 'application/json' -Body $examBody
$uploadJson = curl.exe -s -X POST "$BaseUrl/documentos" -H "Authorization: Bearer $medicoToken" -F "examen_medico_id=$($exam.id)" -F "paciente_id=1" -F "documento=@$tempPdf;type=application/pdf"
$upload = $uploadJson | ConvertFrom-Json
$docId = $upload.documento.id
Invoke-WebRequest -Method GET -Uri "$BaseUrl/documentos/$docId" -Headers $medicoHeaders -UseBasicParsing | Out-Null
$auditFeed = Invoke-RestMethod -Method GET -Uri "$BaseUrl/auditoria" -Headers $adminHeaders
$downloadAudit = $auditFeed | Where-Object { $_.accion -like '*DOCUMENTOS_DESCARGAR*' } | Select-Object -First 1
if ($downloadAudit) {
  $docLines += "[OK] descarga auditada: $($downloadAudit.accion)"
} else {
  $docLines += '[FALLA] no aparecio evento DOCUMENTOS_DESCARGAR en auditoria'
}
Write-CaseFile 'INC-13' 'retest-output.txt' $docLines | Out-Null
$inc13Status = if ($docLines[-1] -match '\[OK\]') { 'passed' } else { 'failed' }
$results['INC-13'] = @{ status = $inc13Status; evidence = @('Evidencias/INC-13/retest-output.txt') }

$jsonPath = Join-Path $evidRoot 'evidence-matrix.json'
$results | ConvertTo-Json -Depth 6 | Set-Content -Path $jsonPath -Encoding UTF8
Write-Host "[OK] Matriz escrita en $jsonPath"

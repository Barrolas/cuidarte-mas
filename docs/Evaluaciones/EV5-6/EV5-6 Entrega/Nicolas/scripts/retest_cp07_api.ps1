# CP-07 / INC-03: token no debe servir tras logout (EV56-03)
# Uso: .\retest_cp07_api.ps1

$Base = $env:CUIDARTE_API_URL
if (-not $Base) { $Base = "http://localhost:4444" }

Write-Host "API: $Base"

$loginBody = @{ nombre_usuario = "medico"; password = "medico" } | ConvertTo-Json
$login = Invoke-RestMethod -Method POST -Uri "$Base/autenticacion/login" -Body $loginBody -ContentType "application/json"
$token = $login.token
if (-not $token) { $token = $login.accessToken }
if (-not $token) {
    Write-Error "No se obtuvo token del login."
    exit 1
}
Write-Host "[OK] Login - token obtenido."

$headers = @{ Authorization = "Bearer $token" }
try {
    $examenesOk = Invoke-WebRequest -Method GET -Uri "$Base/examenes" -Headers $headers -UseBasicParsing
    Write-Host "[OK] GET /examenes con token activo -> $($examenesOk.StatusCode)"
} catch {
    Write-Warning "GET /examenes con token activo fallo: $($_.Exception.Message)"
}

$logoutOk = $false
try {
    Invoke-RestMethod -Method POST -Uri "$Base/autenticacion/logout" -Headers $headers -ContentType "application/json" | Out-Null
    $logoutOk = $true
    Write-Host "[OK] POST /autenticacion/logout"
} catch {
    Write-Host "[FALLA-INC-03] Logout no implementado o error: $($_.Exception.Message)"
}

if (-not $logoutOk) {
    Write-Host "[FALLA] INC-03 abierto: sin revoke server-side; token sigue valido tras logout UI"
    exit 2
}

try {
    $after = Invoke-WebRequest -Method GET -Uri "$Base/examenes" -Headers $headers -UseBasicParsing
    Write-Host "[FALLA] Tras logout, GET /examenes -> $($after.StatusCode) (se esperaba 401)"
    exit 2
} catch {
    $code = $_.Exception.Response.StatusCode.value__
    if ($code -eq 401) {
        Write-Host "[OK] Tras logout, GET /examenes -> 401"
        exit 0
    }
    Write-Host "[?] Tras logout -> HTTP $code"
    exit 3
}
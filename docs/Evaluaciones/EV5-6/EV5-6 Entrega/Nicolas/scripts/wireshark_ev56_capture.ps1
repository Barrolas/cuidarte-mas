param(
  [string]$BaseUrl = ${env:CUIDARTE_API_URL},
  [string]$OutDir = "$(Join-Path $PSScriptRoot "..\Evidencias\Wireshark")"
)

if (-not $BaseUrl) { $BaseUrl = "http://localhost:4444" }
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$Pcap = Join-Path $OutDir "EV56-16-sesion.pcapng"
$Note = Join-Path $OutDir "EV56-16-nota.txt"

if (-not (Get-Command tshark -ErrorAction SilentlyContinue)) {
  "tshark no est? disponible. Captura manual requerida en Wireshark GUI." | Set-Content -Path $Note -Encoding UTF8
  Write-Warning "tshark no disponible; se dej? nota en $Note"
  exit 0
}

$proc = Start-Process tshark -ArgumentList @('-a', 'duration:20', '-f', 'tcp port 3333 or tcp port 4444', '-w', $Pcap) -PassThru -WindowStyle Hidden
Start-Sleep -Seconds 2
$body = @{ nombre_usuario = 'medico'; password = 'medico' } | ConvertTo-Json
$login = Invoke-RestMethod -Method POST -Uri "$BaseUrl/autenticacion/login" -Body $body -ContentType 'application/json'
$headers = @{ Authorization = "Bearer $($login.token)" }
Invoke-WebRequest -Method GET -Uri "$BaseUrl/examenes" -Headers $headers -UseBasicParsing | Out-Null
$proc.WaitForExit()
"Captura generada: $Pcap" | Set-Content -Path $Note -Encoding UTF8
Write-Host "[OK] Captura Wireshark/TShark en $Pcap"

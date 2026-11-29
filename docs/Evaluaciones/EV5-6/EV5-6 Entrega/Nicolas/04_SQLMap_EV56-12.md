# 04 — SQLMap retest (EV56-12)

Solo contra **login de laboratorio** (Docker local). No apuntar a hosts externos.

## Comando típico

Con API en `:4444` (ajusta si tu endpoint difiere):

```powershell
sqlmap -u "http://localhost:4444/auth/login" `
  --data="username=medico&password=medico" `
  --method=POST `
  --batch `
  --level=1 `
  --risk=1 `
  2>&1 | Tee-Object -FilePath "..\Evidencias\SQLMap\EV56-12-sqlmap-output.txt"
```

Si el login es JSON:

```powershell
sqlmap -u "http://localhost:4444/auth/login" `
  --data='{"username":"medico","password":"medico"}' `
  --headers="Content-Type: application/json" `
  --method=POST `
  --batch
```

## Complemento manual (como EP3)

Probar payload en usuario/clave → debe seguir respondiendo **401**, no 500 con stack trace.

## DoD

- Archivo `Evidencias/SQLMap/EV56-12-sqlmap-output.txt` completo  
- Párrafo en bitácora: *inyectable / no inyectable* + CP-04  
- Una oración para §5 del informe (ver [`Handoff_Ninna.md`](./Handoff_Ninna.md))
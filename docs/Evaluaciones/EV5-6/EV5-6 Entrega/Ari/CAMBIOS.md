# Registro de cambios — Cuidarte+ EV5-6 (Seguridad y Calidad)

**Autor:** Ari Araya  
**Fecha:** 30-nov-2026 (America/Santiago)  
**Rama de trabajo:** `fix/merge-pr10` (sobre `dev` tras merge de PR #10)

## 1. Resumen

Se cerraron los incidentes INC-01, INC-04, INC-05 e INC-06, se resolvieron los conflictos del merge de PR #10 y se corrigieron dos bugs post-merge. Además se generó evidencia de JMeter, ZAP baseline, John (before/after), lockout y Wireshark.

## 2. Cambios de seguridad

### INC-01 — Contraseñas en texto plano

- Login usa `bcrypt.compare`.
- Seeds de laboratorio se hashean con `BACKEND/scripts/hash-lab-seeds.js` (cost 1024).
- Verificación John (EV56-14): **antes** (28-nov) «No password hashes loaded»; **después** (30-nov) 3 hashes bcrypt con salts distintos.
- Nota operativa: el script no viene en la imagen Docker; hay que copiarlo al contenedor (`docker cp`) y ejecutarlo tras recrear la BD. Conviene documentarlo en README/Dockerfile (pendiente equipo / Nico).

### INC-04 — Delay artificial

- Se eliminó `delayMiddleware` de las rutas (pacientes, exámenes, documentos).
- Evidencia EV56-04: ~5,03 s → ~0,03 s.

### INC-05 — CORS abierto y headers débiles

- CORS restringido al origen del frontend (`FRONTEND_URL` / `http://localhost:3333`).
- Headers: `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `X-Powered-By` deshabilitado.
- Evidencia EV56-08.

### INC-06 — Detalle de errores internos al cliente

- Helper `sendInternalError` (`utils/httpErrors`): responde `{ error, glosa }` genérico y deja el detalle en el log del servidor.
- Aplicado en catch de rutas (auth, documentos, roles, etc.).
- Probado: upload con IDs inválidos → 500 genérico; logout con token válido → 200 y luego 401 «Token inválido».

### Lockout / rate limit de login (EV56-10)

- `loginRateLimit`: 5 fallos → HTTP 429, ventana ~15 min.
- Evidencia 30-nov: 5× `401` y el 6.º `429`; reintento dentro de la ventana sigue en `429`.

## 3. Resolución de conflictos — PR #10 → `dev`

| Archivo | Criterio aplicado |
|---------|-------------------|
| `app.js` | `getJwtSecret()`; CORS restringido; headers de seguridad; sin `app.use(cors())` abierto |
| Catch blocks | `sendInternalError` (lado `dev`) |
| `documentos.js` | Versión `dev` sin `delayMiddleware` |
| `roles.js` | Solo Express + `sendInternalError`; sin `JWT_SECRET \|\| 'inseguro'` |
| `users.js` | Imports de ambos lados (compatibles) |

## 4. Bugs post-merge (rama `fix/merge-pr10`)

1. **`documentos.js` — `requireRole` duplicado**  
   Se mantuvo la versión `async` (usa `await getUserFromAuthHeader` / `getUserRoles`) y se eliminó la no-async.

2. **`auth.js` — logout**  
   El catch pasó a `sendInternalError(res, err, "Error al cerrar sesión.");` (ya no expone `err.message`).

### Pruebas post-fix

- Login + hash de seeds → OK.
- `POST /documentos` (multer, PDF/JPG/PNG ≤ 10 MB) con `examen_medico_id=2`, `paciente_id=10` → **201**.
- `POST /autenticacion/logout` → **200**; mismo token después → **401**.

## 5. Evidencias (carpeta `Evidencias/`)

- EV56-04 delay, EV56-08 CORS/headers, EV56-10 lockout, EV56-13 JMeter (plan `EV56-13 Cuidarte 5000.jmx`, dashboards A–E; no usar `intento1-2500vu`), EV56-14 John before/after, EV56-15 ZAP baseline after, EV56-17 Wireshark D/E (pcapng sin trackear si pesan demasiado).

### KPIs JMeter (27-nov, 0 % error)

| VU | Samples | Avg | p90 | p95 | Max | Notas |
|----|---------|-----|-----|-----|-----|-------|
| 100 | 52 433 | 201 | 246 | 259 | 593 | Cumple p95 < 300 ms |
| 500 | 77 576 | 970 | 1279 | 1319 | 2380 | Capacidad |
| 1000 | 70 631 | 1929 | 3166 | 3239 | 4671 | Capacidad |
| 2500 | 70 528 | 4368 | 6736 | 6772 | 12 929 | Capacidad |
| 5000 | 127 371 | 10 831 | 13 706 | 13 735 | 30 862 | Techo del host |

Tiempos en ms.

## 6. Riesgos residuales y limitaciones

- Clave débil en seed de prueba (usuario = password). bcrypt protege el almacenamiento; falta política de contraseñas (NFR-SEG). Mitigación parcial: lockout.
- ZAP autenticado quedó parcial → se declara como limitación del informe.
- No versionar ni adjuntar `hashes.txt` ni `john.pot`; no mostrar hashes ni contraseñas en capturas.

## 7. Pendiente operativo

- Abrir/mergear PR de `fix/merge-pr10` + evidencias.
- Sonar final (Skarlett).
- Handoff de KPIs a Ninna.
- Documentar `hash-lab-seeds.js` en README/Dockerfile (equipo / Nico).
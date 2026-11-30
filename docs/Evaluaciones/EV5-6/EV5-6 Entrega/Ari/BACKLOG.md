# BACKLOG — Ari Araya (EV5-6)

**Rol:** Rendimiento, DAST (ZAP), John, headers/CORS, fuerza bruta, Wireshark bajo carga.  
**Tablero:** [`../00_Backlog_Equipo.md`](../00_Backlog_Equipo.md)  
**Análisis:** [`../00_Analisis_Encargo_Final.md`](../00_Analisis_Encargo_Final.md)

Estándares: **25010** (desempeño, seguridad), **27001** (hardening), **29119**; NFR-PERF umbral **300 ms**.

---

## Checklist

- [x] EV56-04 INC-04 quitar delay *(before/after + humo FE 2026-11-25; Nico avisado)*  
- [x] EV56-08 INC-05 CORS + headers *(curl + humo FE + /docs 2026-11-27)*  
- [x] EV56-10 Fuerza bruta / lockout *(5×401 → 429 + ventana 15 min; 2026-11-30)*  
- [x] EV56-13 JMeter → 5000 VU *(A–E 2026-11-27; E = 5000 logins, error HTTP 0 %)*  
- [x] EV56-14 John retest *(before 2026-11-28 abierto; AFTER 2026-11-30: 3 hashes bcrypt cost 1024 → INC-01 cerrado)*  
- [x] EV56-15 ZAP baseline AFTER *(2026-11-28; no autenticado; INC-05 PASS; residual CSP/Permissions-Policy/cache)*  
- [x] EV56-17 Wireshark carga *(pcap + I/O Graph D 2500 y E 5000)*  
- [x] Handoff KPIs a Ninna *(tabla + rutas + estado INC; borrador 2026-11-30)*  

---

## EV56-04 — INC-04 quitar delay (bloqueante para 5000 VU)

1. Buscar `delayMiddleware` / `5000` en backend. **Hecho.**  
2. Medir **antes** con curl. **Hecho** 2026-11-25 00:57: `GET /pacientes` 200 **5.028832 s**, `GET /examenes` 200 **5.053524 s**.  
3. Eliminar delay; rebuild API. **Hecho** — `delayMiddleware` retirado de `pacientes.js`, `examenes.js`, `documentos.js`. Queda `BACKEND/src/middleware/delay.js` sin usos.  
4. Medir **después**. **Hecho** 2026-11-25 01:13: `GET /pacientes` 200 **0.029100 s**, `GET /examenes` 200 **0.031565 s**. Carpeta [`Evidencias/EV56-04/`](./Evidencias/EV56-04/README.md).  
5. Humo FE: login + listados. **Hecho** 2026-11-25 01:32: pacientes 304 / 23 ms, exámenes 304 / 11 ms, listas con datos.  
6. Avisar a Nicolás (Selenium) y liberar JMeter. **Hecho.**

**DoD:** sin espera artificial; timing before/after archivado. **Cumplido** (curl 1 VU + humo FE).

---

## EV56-08 — INC-05 CORS y cabeceras

1. Revisar `cors` / headers en `app.js`. **Hecho** — `app.use(cors())` sin origen.  
2. CORS al origen FE (`http://localhost:3333`), no `*`. **Hecho.**  
3. Headers: `X-Content-Type-Options`, `X-Frame-Options`, ocultar `X-Powered-By` si aplica. **Hecho** en `BACKEND/src/app.js`.  
4. Verificar con `curl -i`; no romper FE ni `/docs`. **Hecho** 2026-11-27: ANTES `Allow-Origin: *` + `X-Powered-By`; DESPUÉS origen acotado, `evil.example` sin `Allow-Origin`, `nosniff` + `DENY`. Humo FE login/listados 200; Swagger `/docs` abre.  
5. Evidencias TXT/PNG. **Hecho** — [`Evidencias/EV56-08/`](./Evidencias/EV56-08/README.md) (`*-INC-05.png`).

**DoD:** headers presentes; FE operativo. **Cumplido.** OPTIONS no capturado (filtro Fetch/XHR). No merge a `main` hasta retest de equipo.

---

## EV56-10 — Fuerza bruta (pizarrón)

1. **Antes:** N intentos fallidos de login sin bloqueo (captura/conteo).  
2. Mitigación: `loginRateLimit` (5 fallos → 429, ventana ~15 min).  
3. **Después (2026-11-30):** 5× 401 + 6.º 429; reintento en ventana → 429.  
4. Relacionar con ISO 25010 (seguridad) y REC lockout de EV2.  
5. Entregar evidencia a Ninna — carpeta [`Evidencias/EV56-10/`](./Evidencias/EV56-10/).

**DoD:** caso SEG documentado con 401→429. **Cumplido** 2026-11-30.

## EV56-13 — JMeter 5000 usuarios (obligatorio)

**Precondición:** EV56-04 hecho.

1. Plan `.jmx` no-GUI con login + GET de lectura (exámenes/pacientes). **Hecho** — `EV56-13 Cuidarte 5000.jmx`.  
2. Ramp: 100 → 500 → 1000 → 2500 → **5000**. **Hecho** 2026-11-27. Primer intento E leyó 2500 VU (jmx sin guardar); reintento E: **5000 logins**.  
3. Registrar por fase: samples, avg, p90, p95, error %, throughput. **Hecho** — tabla en [`Evidencias/EV56-13/README.md`](./Evidencias/EV56-13/README.md). Sin PNG de CPU/RAM.  
4. Dashboard HTML desde `.jtl`. **Hecho** `dashboard-faseA`…`dashboard-faseE`.  
5. Comparar p95 vs **300 ms**. Solo **fase A** cumple (GET p95 ~266 ms). B–E residual de capacidad (0 % error HTTP).  
6. Intento 5000: **Hecho** (error HTTP 0 %; p95 GET ~14,5 s; throughput 344 txn/s).

**DoD:** intento 5000 documentado + gráficos para §5.1. **Cumplido.**

---

## EV56-14 — John retest (post-bcrypt)

1. Esperar EV56-01 / bcrypt en BD. **Hecho** (login con `bcrypt.compare` + `hash-lab-seeds.js`).  
2. Extraer hashes a archivo de laboratorio. **Hecho** (`hashes.txt` no versionado; borrado tras la prueba).  
3. Ejecutar John `--format=bcrypt`. **Before 2026-11-28:** No password hashes loaded. **After 2026-11-30:** Loaded 3 password hashes, 3 salts, cost 1024.  
4. Evidencia terminal + conclusión CP-15. **Hecho** — [`Evidencias/EV56-14/`](./Evidencias/EV56-14/README.md).

**DoD:** INC-01 verificado desde lado hashes. **Cumplido** 2026-11-30. Riesgo residual: clave débil en seed (usuario = password); mitiga lockout; falta política de contraseñas.

## EV56-15 — ZAP autenticado

1. Baseline o reuso EV2: alertas High/Medium/Low. **Hecho** (AFTER 2026-11-28; baseline EV2 ya existía).  
2. Tras EV56-08: ZAP con Bearer médico/paciente. **Parcial** — `zap-baseline.py` **sin** Bearer; 3 URLs (`/`, robots, sitemap).  
3. Exportar reporte HTML/PDF. **Hecho** — `EV56-15-zap-baseline-after.html` (ZAP 2.17.0).  
4. Tabla alerta → severidad → estado + **≥1 solución**. **Hecho** — INC-05: 10020 / 10021 / 10037 / 10098 **PASS**. Residual: CSP 10055 Medium, Permissions-Policy 10063 Low, cache 10049 Info.  
5. Cruzar con headers curl. **Hecho** vs [`Evidencias/EV56-08/`](./Evidencias/EV56-08/README.md).

**DoD:** reporte + ≥1 hallazgo cerrado. **Cumplido** (headers INC-05). Scan autenticado **no** corrido. FAIL 0 · WARN-NEW 3 · PASS 65. Carpeta [`Evidencias/EV56-15/`](./Evidencias/EV56-15/README.md).

---

## EV56-17 — Wireshark bajo carga

1. Iniciar captura en puerto API antes de fase alta de JMeter. **Hecho** — loopback, `tcp.port == 4444`, fases D y E.  
2. Guardar `.pcapng` + I/O Graph / retransmissions. **Hecho** — [`Evidencias/EV56-17/`](./Evidencias/EV56-17/README.md). D: errores TCP ≈ 0. E: errores TCP ~200–280 s.  
3. Párrafo corto para Ninna (volumen, errores TCP). **Hecho** en el README de EV56-17.

**DoD:** anexo de red ligado a estrés. **Cumplido.**

---

## Handoff a Ninna

Insumos listos en evidencias (borrador 2026-11-30; ver también [`CAMBIOS.md`](./CAMBIOS.md)):

1. Tabla fases JMeter — [`Evidencias/EV56-13/README.md`](./Evidencias/EV56-13/README.md).  
2. Paths: ZAP [`EV56-15`](./Evidencias/EV56-15/README.md) · John [`EV56-14`](./Evidencias/EV56-14/README.md) · headers [`EV56-08`](./Evidencias/EV56-08/README.md) · Wireshark [`EV56-17`](./Evidencias/EV56-17/README.md) · lockout [`EV56-10`](./Evidencias/EV56-10/).  
3. CP-04 (delay) mitigado · CP-05 (headers) mitigado · CP-15 **Pass** (John AFTER bcrypt) · SEG fuerza bruta **mitigado** (EV56-10).  
4. Remediación: INC-01, INC-04, INC-05, INC-06 **cerrados**.  
5. Gráficos: latencia vs VU y error % en dashboards JMeter; before/after delay en EV56-04.  
6. Limitación: ZAP autenticado parcial.

## Orden sugerido

| Bloque | Foco |
|--------|------|
| 1 | EV56-04 |
| 2 | EV56-08 + sync lockout |
| 3 | EV56-13 fases A–C |
| 4 | EV56-13 D–E + EV56-17 |
| 5 | EV56-14 + EV56-15 + handoff |

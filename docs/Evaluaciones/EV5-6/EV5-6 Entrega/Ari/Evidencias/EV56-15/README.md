# EV56-15 — ZAP baseline AFTER (INC-05)

**Estado:** AFTER de cabeceras archivado. Baseline **no autenticado** (`zap-baseline.py` → 3 URLs).  
**Ejecutora:** Ari Araya  
**Fecha:** 2026-11-28 ~17:16–17:17 (UTC-3)  
**Herramienta:** OWASP ZAP 2.17.0 (`ghcr.io/zaproxy/zaproxy:stable`)  
**Relacionado:** EV56-08 / INC-05; cruzar con curl [`../EV56-08/`](../EV56-08/README.md)

Target: `http://host.docker.internal:4444`. Compose API `:4444` Up (`Zap-1.png`). HTML generado `Sat, 28 Nov 2026 20:02:56` (reloj del contenedor).

El código de salida ≠ 0 y el texto “container error” de Docker son el **WARN-NEW: 3** de ZAP, no un crash.

## Archivos

| Archivo | Qué es |
|---------|--------|
| `Zap-1.png` | Compose up + pull de `ghcr.io/zaproxy/zaproxy:stable` (~17:16) |
| `Zap-2.png` | Resumen: FAIL 0 · WARN-NEW 3 · PASS 65 (~17:17) |
| `EV56-15-zap-baseline-after.html` | Reporte traditional-html (solo lista alertas = los 3 WARN) |
| `zap.yaml` | Plan Automation Framework del baseline (spider 1 min) |
| `EV56-15-zap-resumen.txt` | Transcripción del resumen (no se inventó corrida) |

## Hallazgos INC-05 (cerrados)

El HTML no lista PASSes. En el log del baseline (`Zap-2.png` + 65 PASS) **no** reaparecen como WARN las reglas que INC-05 debía cerrar:

| Regla | ID | Estado AFTER |
|-------|-----|----------------|
| Anti-clickjacking Header | 10020 | **PASS** (`X-Frame-Options: DENY`, EV56-08) |
| X-Content-Type-Options Header Missing | 10021 | **PASS** (`nosniff`) |
| X-Powered-By information leak | 10037 | **PASS** (header oculto) |
| Cross-Domain Misconfiguration | 10098 | **PASS** (CORS acotado; no está en WARN-NEW) |

Eso es el **≥1 hallazgo cerrado** vs EV2 / curl ANTES de EV56-08.

## Residuales (HTML)

| Alerta | Risk | Inst. | Lectura |
|--------|------|-------|---------|
| CSP: Failure to Define Directive [10055] | Medium | 2 | 404 `robots.txt` / `sitemap.xml`; no hay CSP |
| Permissions Policy Header Not Set [10063] | Low | 2 | mismos 404 |
| Storable and Cacheable Content [10049] | Informational | 3 | `/` 200 + 404s |

No se mitigaron en este ciclo (fuera de INC-05).

## Limitación

Spider: **3 URLs** (`/`, `/robots.txt`, `/sitemap.xml`). Sin Bearer; no recorre `/pacientes` ni `/examenes`. El DoD “ZAP autenticado” queda **parcial**: AFTER de headers sí; scan autenticado no corrido.

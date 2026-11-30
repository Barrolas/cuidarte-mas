# Bitácora EV5-6 — Nicolás Barra

**Ciclo:** mitigación + retest  
**Ambiente:** Docker FE `:3333` / API `:4444`  
**Branch:** _feature/nicolas-ev3_  
**Estados:** `Verificado` | `En curso` | `Abierto` | `Bloqueado`

---

## Resumen ejecución

| Fecha | ID / CP | Capa | Resultado | Evidencia | INC / EV56 | Notas |
|-------|---------|------|-----------|-----------|------------|-------|
| 29-11-2026 | EV56-00 baseline | config+API | Verificado | Evidencias/Baseline/ | EV56-00 | Snapshot grep JWT + CP-07. |
| 29-11-2026 | INC-01 / CP-01 | API+UI | Verificado | Evidencias/INC-01/ | EV56-01 | bcrypt + hash seeds; Ley 19.628 art. 11. |
| 29-11-2026 | INC-02 | config | Verificado | Evidencias/INC-02/ | EV56-02 | JWT solo por entorno; sin fallback inseguro. |
| 29-11-2026 | CP-07 / INC-03 | API+UI | Verificado | Evidencias/CP-07/, INC-03/ | EV56-03 | logout revoca; GET /examenes → 401. |
| 29-11-2026 | INC-07 | API | Verificado | Evidencias/INC-07/ | EV56-05 | /roles: 401/403/200 según rol. |
| 29-11-2026 | INC-14 | API | Verificado | Evidencias/INC-14/ | EV56-06 | POST /auditoria solo admin. |
| 29-11-2026 | INC-13 / CP-03 | ambas | Verificado | Evidencias/INC-13/ | EV56-07 | DOCUMENTOS_DESCARGAR en auditoría. |
| 29-11-2026 | EV56-11 Selenium | UI auto | Verificado | Evidencias/Selenium/EV56-11-* | EV56-11 | Suite Gherkin 17/17. |
| 30-11-2026 | EV56-11 Selenium retest | UI auto | Verificado | Evidencias/Selenium/EV56-11-retest-final-* | EV56-11 | Retest sobre `9da03b4` (post PR #14 Skarlett); 17/17 en 2m24s. |
| 29-11-2026 | EV56-12 SQLMap | API | Verificado | Evidencias/SQLMap/ | CP-04 | No inyectable. |
| 29-11-2026 | EV56-16 Wireshark | red | Verificado | Evidencias/Wireshark/ | CP-14 apoyo | Sin tshark: nota EV56-16-nota.txt (captura GUI pendiente opcional). |

---

## Mitigaciones (código)

| Fecha | INC | Commit / PR | Verificado por (test) | Notas |
|-------|-----|-------------|------------------------|-------|
| 29-11-2026 | INC-01 | local / Docker rebuild | login + db-hash-sample + AUTH-05 | bcrypt cost 10; seeds lab sin cambiar clave. |
| 29-11-2026 | INC-02 | local / Docker rebuild | grep-after + login | getJwtSecret() fail-fast. |
| 29-11-2026 | INC-03 | local / Docker rebuild | retest_cp07 + AUTH-03 | token_revocados + FE logout API. |
| 29-11-2026 | INC-07 | local / Docker rebuild | matriz /roles | solo admin. |
| 29-11-2026 | INC-14 | local / Docker rebuild | POST médico → 403 | escritura interna intacta. |
| 29-11-2026 | INC-13 | local / Docker rebuild | download + GET /auditoria | evento DOCUMENTOS_DESCARGAR. |

---

## Selenium KPI (completar tras pytest)

| total | passed | failed | skipped | duración (s) | reporte |
|-------|--------|--------|-----------|--------------|---------|
| 17 | 17 | 0 | 0 | 143 | Evidencias/Selenium/EV56-11-report.json |

---

## Apoyo Ari (EV56-10 lockout)

| Fecha | Qué hiciste | Evidencia |
|-------|-------------|-----------|
| 29-11-2026 | Rate-limit login (5 fallos → 429) | Evidencias/INC-01/lockout-output.txt |

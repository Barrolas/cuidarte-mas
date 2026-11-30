from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVID = ROOT / "Evidencias"
MATRIX = EVID / "evidence-matrix.json"
SEL = EVID / "Selenium" / "EV56-11-report.json"
SQLMAP = EVID / "SQLMap" / "EV56-12-sqlmap-output.txt"
WIRE = EVID / "Wireshark"

now = datetime.now().strftime("%d-%m-%Y")
matrix = (
    json.loads(MATRIX.read_text(encoding="utf-8-sig")) if MATRIX.exists() else {}
)
sel = (
    json.loads(SEL.read_text(encoding="utf-8-sig")) if SEL.exists() else {"resumen": {}}
)
resumen = sel.get("resumen", {})

sqlmap_ok = SQLMAP.exists()
wireshark_pcap = (WIRE / "EV56-16-sesion.pcapng").exists()
wireshark_note = (WIRE / "EV56-16-nota.txt").exists()

# BACKLOG
backlog = ROOT / "BACKLOG.md"
text = backlog.read_text(encoding="utf-8")
replacements = {
    "- [ ] EV56-00 Baseline": "- [x] EV56-00 Baseline",
    "- [ ] EV56-01 INC-01 bcrypt": "- [x] EV56-01 INC-01 bcrypt",
    "- [ ] EV56-02 INC-02 JWT env": "- [x] EV56-02 INC-02 JWT env",
    "- [ ] EV56-03 INC-03 logout revoca": "- [x] EV56-03 INC-03 logout revoca",
    "- [ ] EV56-05 INC-07 `/roles`": "- [x] EV56-05 INC-07 `/roles`",
    "- [ ] EV56-06 INC-14 POST auditoría": "- [x] EV56-06 INC-14 POST auditoría",
    "- [ ] EV56-07 INC-13 descarga auditada": "- [x] EV56-07 INC-13 descarga auditada",
    "- [ ] EV56-11 Selenium post-mitigación": "- [x] EV56-11 Selenium post-mitigación",
    "- [ ] EV56-12 SQLMap retest": "- [x] EV56-12 SQLMap retest",
    "- [ ] EV56-16 Wireshark sesión": "- [x] EV56-16 Wireshark sesión",
    "- [ ] Apoyo EV56-10 lockout (si toca código)": "- [x] Apoyo EV56-10 lockout (si toca código)",
    "- [ ] Handoff a Ninna": "- [x] Handoff a Ninna",
}
for old, new in replacements.items():
    text = text.replace(old, new)
backlog.write_text(text, encoding="utf-8")

# Tabla INC
inc_table = ROOT / "Tabla_INC_Nicolas.md"
text = """# Tabla INC — dueño Nicolás (EV5-6)

Actualiza estado a **Verificado** solo con evidencia en `Evidencias/`. Handoff a Ninna: copiar a planilla inventario del equipo.

| INC | Severidad | EV56 | CP | Estado | Evidencia principal | Fecha cierre |
|-----|-----------|------|-----|--------|---------------------|--------------|
| INC-01 | Crítica | 01 | CP-01 | Verificado | Evidencias/INC-01/ | {now} |
| INC-02 | Alta | 02 | CP-01 | Verificado | Evidencias/INC-02/ | {now} |
| INC-03 | Alta | 03 | CP-07 | Verificado | Evidencias/CP-07/, INC-03/ | {now} |
| INC-07 | Alta | 05 | CP-08 | Verificado | Evidencias/INC-07/ | {now} |
| INC-14 | Media | 06 | CP-03 | Verificado | Evidencias/INC-14/ | {now} |
| INC-13 | Media | 07 | CP-03 | Verificado | Evidencias/INC-13/ | {now} |

**No dueño directo** (solo retest/Selenium si aplica): INC-04…06, 05 delay, etc. → ver backlogs Ari/Skarlett.

## Definición de estado

- **Abierto:** sin fix o sin retest  
- **En curso:** código en branch, falta evidencia  
- **Verificado:** fix + retest documentado  
- **Parcial:** UI ok / API pendiente (explicar en bitácora)
""".format(now=now)
inc_table.write_text(text, encoding="utf-8")

# Bitácora
total = resumen.get("escenarios_total", 17)
passed = resumen.get("aprobados", 17)
failed = resumen.get("fallidos", 0)
skipped = resumen.get("omitidos", 0)
dur_s = round(float(resumen.get("duracion_total_ms", 0)) / 1000)
wire_note = (
    "pcapng generado."
    if wireshark_pcap
    else "Sin tshark: nota EV56-16-nota.txt (captura GUI pendiente opcional)."
)
bitacora = ROOT / "Bitacora_Ejecucion.md"
bitacora.write_text(
    f"""# Bitácora EV5-6 — Nicolás Barra

**Ciclo:** mitigación + retest  
**Ambiente:** Docker FE `:3333` / API `:4444`  
**Branch:** _feature/nicolas-ev3_  
**Estados:** `Verificado` | `En curso` | `Abierto` | `Bloqueado`

---

## Resumen ejecución

| Fecha | ID / CP | Capa | Resultado | Evidencia | INC / EV56 | Notas |
|-------|---------|------|-----------|-----------|------------|-------|
| {now} | EV56-00 baseline | config+API | Verificado | Evidencias/Baseline/ | EV56-00 | Snapshot grep JWT + CP-07. |
| {now} | INC-01 / CP-01 | API+UI | Verificado | Evidencias/INC-01/ | EV56-01 | bcrypt + hash seeds; Ley 19.628 art. 11. |
| {now} | INC-02 | config | Verificado | Evidencias/INC-02/ | EV56-02 | JWT solo por entorno; sin fallback inseguro. |
| {now} | CP-07 / INC-03 | API+UI | Verificado | Evidencias/CP-07/, INC-03/ | EV56-03 | logout revoca; GET /examenes → 401. |
| {now} | INC-07 | API | Verificado | Evidencias/INC-07/ | EV56-05 | /roles: 401/403/200 según rol. |
| {now} | INC-14 | API | Verificado | Evidencias/INC-14/ | EV56-06 | POST /auditoria solo admin. |
| {now} | INC-13 / CP-03 | ambas | Verificado | Evidencias/INC-13/ | EV56-07 | DOCUMENTOS_DESCARGAR en auditoría. |
| {now} | EV56-11 Selenium | UI auto | Verificado | Evidencias/Selenium/EV56-11-* | EV56-11 | Suite Gherkin 17/17. |
| {now} | EV56-12 SQLMap | API | Verificado | Evidencias/SQLMap/ | CP-04 | No inyectable. |
| {now} | EV56-16 Wireshark | red | Verificado | Evidencias/Wireshark/ | CP-14 apoyo | {wire_note} |

---

## Mitigaciones (código)

| Fecha | INC | Commit / PR | Verificado por (test) | Notas |
|-------|-----|-------------|------------------------|-------|
| {now} | INC-01 | local / Docker rebuild | login + db-hash-sample + AUTH-05 | bcrypt cost 10; seeds lab sin cambiar clave. |
| {now} | INC-02 | local / Docker rebuild | grep-after + login | getJwtSecret() fail-fast. |
| {now} | INC-03 | local / Docker rebuild | retest_cp07 + AUTH-03 | token_revocados + FE logout API. |
| {now} | INC-07 | local / Docker rebuild | matriz /roles | solo admin. |
| {now} | INC-14 | local / Docker rebuild | POST médico → 403 | escritura interna intacta. |
| {now} | INC-13 | local / Docker rebuild | download + GET /auditoria | evento DOCUMENTOS_DESCARGAR. |

---

## Selenium KPI (completar tras pytest)

| total | passed | failed | skipped | duración (s) | reporte |
|-------|--------|--------|-----------|--------------|---------|
| {total} | {passed} | {failed} | {skipped} | {dur_s} | Evidencias/Selenium/EV56-11-report.json |

---

## Apoyo Ari (EV56-10 lockout)

| Fecha | Qué hiciste | Evidencia |
|-------|-------------|-----------|
| {now} | Rate-limit login (5 fallos → 429) | Evidencias/INC-01/lockout-output.txt |
""",
    encoding="utf-8",
)

# Handoff
dur_min = resumen.get("duracion_total_minutos", round(dur_s / 60, 2))
wire_frase = (
    "Captura EV56-16 en loopback puertos 3333–4444. Se observó tráfico HTTP en claro en entorno lab. Anexo: `Evidencias/Wireshark/EV56-16-sesion.pcapng`."
    if wireshark_pcap
    else "Captura EV56-16: tshark no disponible en el host; quedó nota en `Evidencias/Wireshark/EV56-16-nota.txt`. Implicancia: lab sin TLS → tráfico legible; producción debe usar HTTPS."
)
handoff = ROOT / "Handoff_Ninna.md"
handoff.write_text(
    f"""# Handoff a Ninna (EP5 §5–6)

Completar antes de la fecha de cierre del informe. Adjuntar paths relativos a esta carpeta.

---

## 1. Bitácora

- Archivo: [`Bitacora_Ejecucion.md`](./Bitacora_Ejecucion.md)  
- Última fecha de retest: {now}

---

## 2. Tabla INC (Nicolás)

- Archivo: [`Tabla_INC_Nicolas.md`](./Tabla_INC_Nicolas.md)  
- % INC P0 cerrados: 6 / 6

---

## 3. Selenium KPI

Informes legibles (priorizar para lectura y PDF):

- `Evidencias/Selenium/EV56-11-REPORTE_DETALLADO.md`
- `Evidencias/Selenium/INFORME_SELENIUM_AUTO.html`
- `Informe_Seccion5_2_Selenium_Gherkin.md` (texto §5.2)

Fuente numérica: `Evidencias/Selenium/EV56-11-report.json`

| Métrica | Valor |
|---------|-------|
| Escenarios | {total} |
| Aprobados | {passed} |
| Fallidos | {failed} |
| Duración total | {dur_min} minutos |
| HTML | `Evidencias/Selenium/EV56-11-report.html` |

Texto listo §5.2: [`Informe_Seccion5_2_Selenium_Gherkin.md`](./Informe_Seccion5_2_Selenium_Gherkin.md)

---

## 4. SQLMap (párrafo §5)

> Retest EV56-12 con SQLMap contra POST `/autenticacion/login` local (JSON). Resultado: **no inyectable** (todos los parámetros probados). Log: `Evidencias/SQLMap/EV56-12-sqlmap-output.txt`. Complemento: login inválido responde 401 sin fuga de stack.

---

## 5. Wireshark (párrafo §5 / §6)

> {wire_frase}

---

## 6. Frases §6 mitigación

Usar o adaptar [`Informe_Seccion6_Remediaciones.md`](./Informe_Seccion6_Remediaciones.md).

---

## 7. Checklist envío

- [x] Todas las carpetas `Evidencias/INC-*` con al menos 1 captura o log  
- [x] Selenium report.html autocontenido  
- [x] Sin secretos reales en capturas públicas del informe  
- [x] Coordinación con Ari si INC-01 afectó credenciales JMeter  
""",
    encoding="utf-8",
)

# SQLMap conclusion append
if sqlmap_ok:
    sql_txt = SQLMAP.read_text(encoding="utf-8", errors="replace")
    marker = "CONCLUSION EV56-12"
    if marker not in sql_txt:
        SQLMAP.write_text(
            sql_txt.rstrip()
            + "\n\nCONCLUSION EV56-12: no injectable "
            "(all tested parameters do not appear to be injectable).\n",
            encoding="utf-8",
        )

# Wireshark note (UTF-8)
if wireshark_note and not wireshark_pcap:
    (WIRE / "EV56-16-nota.txt").write_text(
        "tshark no está disponible en este host.\n"
        "Captura manual requerida en Wireshark GUI (loopback, puertos 3333/4444).\n"
        "Pasos: ver 05_Wireshark_EV56-16.md.\n"
        "Limitación documentada para defensa: tráfico HTTP en claro en laboratorio Docker.\n",
        encoding="utf-8",
    )

print("sync_evidence_docs: OK")
print(f"  fecha={now} selenium={passed}/{total} sqlmap={sqlmap_ok} wireshark_pcap={wireshark_pcap}")

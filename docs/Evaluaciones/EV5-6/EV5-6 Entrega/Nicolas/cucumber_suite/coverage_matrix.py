"""Matriz de cobertura CP / INC (Nicolás) para informes EV56-11."""
from __future__ import annotations

import html
from pathlib import Path

NICOLAS = Path(__file__).resolve().parent.parent
CP07_LOG = NICOLAS / "Evidencias" / "CP-07" / "retest-api-output.txt"

# CP del playbook EV2 de Nicolás + relación con Selenium actual (cucumber_suite).
CP_COBERTURA: list[dict[str, str]] = [
    {
        "cp": "CP-01",
        "titulo": "Autenticación válida e inválida",
        "inc": "INC-01, INC-02",
        "selenium": "Sí (parcial)",
        "escenarios": "AUTH-01, AUTH-02, AUTH-05",
        "herramienta": "Postman + revisión DB/hash",
        "limite": "La UI no prueba bcrypt ni JWT en repositorio.",
    },
    {
        "cp": "CP-02",
        "titulo": "Médico registra examen",
        "inc": "—",
        "selenium": "Parcial",
        "escenarios": "EXA-01 (listado/edición; no crea examen nuevo)",
        "herramienta": "UI manual o Postman POST /examenes",
        "limite": "Falta escenario Gherkin de alta de examen.",
    },
    {
        "cp": "CP-03",
        "titulo": "Auditoría de acciones críticas",
        "inc": "INC-13, INC-14",
        "selenium": "No",
        "escenarios": "—",
        "herramienta": "Postman (upload, auditoría, POST /auditoría)",
        "limite": "Evidencia en Evidencias/INC-13, INC-14.",
    },
    {
        "cp": "CP-04",
        "titulo": "SQLi en login (laboratorio)",
        "inc": "—",
        "selenium": "No",
        "escenarios": "—",
        "herramienta": "SQLMap (EV56-12)",
        "limite": "Prueba de seguridad, no automatización UI.",
    },
    {
        "cp": "CP-07",
        "titulo": "Cierre de sesión y revocación JWT",
        "inc": "INC-03",
        "selenium": "Parcial",
        "escenarios": "AUTH-03 (solo UI /login)",
        "herramienta": "Script Postman `retest_cp07_api.ps1`",
        "limite": "Revocación token es API; ver REPORTE_CP07_API.md.",
    },
    {
        "cp": "CP-08",
        "titulo": "Administración de usuarios (RBAC)",
        "inc": "INC-07",
        "selenium": "Sí",
        "escenarios": "RBAC-01, RBAC-02",
        "herramienta": "Postman GET /usuarios, /roles",
        "limite": "Ruta /roles y mutaciones API fuera de la suite UI.",
    },
    {
        "cp": "CP-09",
        "titulo": "Registro rápido paciente",
        "inc": "INC-10 (si aplica)",
        "selenium": "Sí",
        "escenarios": "REG-01",
        "herramienta": "UI /registro (+ clave débil manual)",
        "limite": "Usuario único por corrida; validación de clave débil no automatizada.",
    },
    {
        "cp": "CP-10",
        "titulo": "Gestión de pacientes",
        "inc": "—",
        "selenium": "Sí (parcial)",
        "escenarios": "PAC-01, PAC-02, PAC-03",
        "herramienta": "—",
        "limite": "PAC-03 usa formulario mínimo; no borrado de paciente.",
    },
    {
        "cp": "CP-11",
        "titulo": "Editar / baja lógica exámenes",
        "inc": "—",
        "selenium": "Parcial",
        "escenarios": "EXA-01, EXA-02, EXA-04",
        "herramienta": "—",
        "limite": "EXA-04 requiere sesión admin; examen sintético.",
    },
    {
        "cp": "CP-12",
        "titulo": "Paciente ve solo sus resultados",
        "inc": "—",
        "selenium": "Sí",
        "escenarios": "RBAC-03, RES-01",
        "herramienta": "Postman IDOR (GET ajenos)",
        "limite": "Selenium valida menú/vista; IDOR es API.",
    },
    {
        "cp": "CP-13",
        "titulo": "Documentos (formatos, storage)",
        "inc": "INC-15, INC-16",
        "selenium": "No",
        "escenarios": "—",
        "herramienta": "UI upload + inspección storage",
        "limite": "Sin pasos de adjuntar PDF en Gherkin.",
    },
    {
        "cp": "CP-14",
        "titulo": "Tráfico / TLS (Wireshark)",
        "inc": "—",
        "selenium": "No",
        "escenarios": "—",
        "herramienta": "Wireshark (EV56-16)",
        "limite": "Dueño Skarlett; no es prueba Selenium.",
    },
]

INC_NICOLAS: list[dict[str, str]] = [
    {
        "inc": "INC-01",
        "cp": "CP-01",
        "titulo": "Contraseñas sin bcrypt",
        "selenium": "No sustituye retest",
        "mitigacion": "EV56-01",
        "evidencia": "Postman + DB",
    },
    {
        "inc": "INC-02",
        "cp": "CP-01",
        "titulo": "JWT secreto expuesto",
        "selenium": "No sustituye retest",
        "mitigacion": "EV56-02",
        "evidencia": "grep + login",
    },
    {
        "inc": "INC-03",
        "cp": "CP-07",
        "titulo": "Token válido tras logout",
        "selenium": "AUTH-03 solo UI",
        "mitigacion": "EV56-03",
        "evidencia": "CP-07 API (parcial en corrida actual)",
    },
    {
        "inc": "INC-07",
        "cp": "CP-08",
        "titulo": "Ruta /roles sin protección",
        "selenium": "No cubre /roles API",
        "mitigacion": "EV56-05",
        "evidencia": "Postman matriz",
    },
    {
        "inc": "INC-13",
        "cp": "CP-03",
        "titulo": "Descarga sin auditoría",
        "selenium": "No",
        "mitigacion": "EV56-07",
        "evidencia": "GET /auditoria",
    },
    {
        "inc": "INC-14",
        "cp": "CP-03",
        "titulo": "POST /auditoría abierto",
        "selenium": "No",
        "mitigacion": "EV56-06",
        "evidencia": "Postman negativo",
    },
]


def _cp07_api_nota() -> str:
    if not CP07_LOG.is_file():
        return "Sin log CP-07 en esta carpeta."
    text = CP07_LOG.read_text(encoding="utf-8", errors="replace")
    if "404" in text and "logout" in text.lower():
        return "Retest API CP-07: logout 404 — INC-03 abierto."
    if "401" in text:
        return "Retest API CP-07: token revocado (401)."
    return "Ver retest-api-output.txt."


def _estado_ui(cp: str, payload: dict) -> str:
    estados = [
        t.get("status", "")
        for t in payload.get("tests", [])
        if cp in (t.get("cp") or "")
    ]
    if not estados:
        return "— (sin escenario UI)"
    if all(s == "passed" for s in estados):
        return "UI aprobada (corrida EV56-11)"
    if any(s == "failed" for s in estados):
        return "UI con fallos"
    return "UI parcial"


def enrich_with_run(payload: dict) -> tuple[list[dict], list[dict]]:
    cp_rows = []
    for row in CP_COBERTURA:
        cp = row["cp"]
        r = {**row, "corrida_ui": _estado_ui(cp, payload)}
        if cp == "CP-07":
            r["limite"] = f"{row['limite']} {_cp07_api_nota()}"
        cp_rows.append(r)
    return cp_rows, list(INC_NICOLAS)


def markdown_cobertura(payload: dict) -> str:
    cp_rows, inc_rows = enrich_with_run(payload)
    lines = [
        "## Cobertura de casos de prueba (CP) — alcance Selenium",
        "",
        "La suite **EV56-11** automatiza solo flujos con escenario Gherkin y pantallas "
        "ya soportadas en `cucumber_suite/`. Los demás CP se retestean con Postman, SQLMap "
        "o Wireshark según el backlog.",
        "",
        "| CP | Descripción | INC | ¿Selenium? | Escenarios | Otra evidencia | Límite / nota | UI esta corrida |",
        "|----|-------------|-----|------------|------------|----------------|---------------|-----------------|",
    ]
    for r in cp_rows:
        lines.append(
            f"| {r['cp']} | {r['titulo']} | {r['inc']} | {r['selenium']} | {r['escenarios']} | "
            f"{r['herramienta']} | {r['limite']} | {r['corrida_ui']} |"
        )
    lines.extend(
        [
            "",
            "## Incidentes (INC) — Nicolás vs automatización UI",
            "",
            "| INC | CP | Descripción | Qué aporta Selenium | Mitigación | Evidencia principal |",
            "|-----|-----|-------------|---------------------|------------|---------------------|",
        ]
    )
    for r in inc_rows:
        lines.append(
            f"| {r['inc']} | {r['cp']} | {r['titulo']} | {r['selenium']} | "
            f"{r['mitigacion']} | {r['evidencia']} |"
        )
    lines.append("")
    return "\n".join(lines)


def html_cobertura(payload: dict) -> str:
    cp_rows, inc_rows = enrich_with_run(payload)
    cp_tr = ""
    esc = html.escape
    for r in cp_rows:
        cp_tr += (
            f"<tr><td><strong>{esc(r['cp'])}</strong></td>"
            f"<td>{esc(r['titulo'])}</td><td>{esc(r['inc'])}</td>"
            f"<td>{esc(r['selenium'])}</td><td><code>{esc(r['escenarios'])}</code></td>"
            f"<td>{esc(r['herramienta'])}</td>"
            f"<td style='font-size:0.9rem'>{esc(r['limite'])}</td>"
            f"<td>{esc(r['corrida_ui'])}</td></tr>"
        )
    inc_tr = ""
    for r in inc_rows:
        inc_tr += (
            f"<tr><td><strong>{esc(r['inc'])}</strong></td><td>{esc(r['cp'])}</td>"
            f"<td>{esc(r['titulo'])}</td><td>{esc(r['selenium'])}</td>"
            f"<td>{esc(r['mitigacion'])}</td><td>{esc(r['evidencia'])}</td></tr>"
        )
    return f"""
<h2>Cobertura CP e INC (qué prueba Selenium y qué no)</h2>
<p>La corrida EV56-11 <strong>no reemplaza</strong> todos los casos del playbook EP2/EP3.
Solo ejecuta escenarios con feature Gherkin en <code>cucumber_suite/</code>. El resto debe documentarse con Postman, SQLMap o Wireshark.</p>
<h3>Matriz por caso de prueba (CP)</h3>
<table class="resumen" style="margin-bottom:20px;font-size:0.92rem">
<tr>
  <th>CP</th><th>Descripción</th><th>INC</th><th>¿Selenium?</th>
  <th>Escenarios</th><th>Otra herramienta</th><th>Nota</th><th>UI corrida actual</th>
</tr>
{cp_tr}
</table>
<h3>Incidentes asignados (INC)</h3>
<table class="resumen" style="margin-bottom:24px;font-size:0.92rem">
<tr>
  <th>INC</th><th>CP</th><th>Descripción</th><th>Rol de Selenium</th>
  <th>Tarea EV56</th><th>Evidencia esperada</th>
</tr>
{inc_tr}
</table>
"""
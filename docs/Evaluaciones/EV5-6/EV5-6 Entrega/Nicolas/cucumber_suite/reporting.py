"""Reportes legibles: JSON, TXT estructurado y Markdown detallado."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from evidence import case_id_from_node_name
from scenario_catalog import _etiqueta_ejecucion, descripcion_resultado_narrativa, enrich_test, resumen_resultado_natural

EVIDENCIAS = Path(__file__).resolve().parent.parent / "Evidencias" / "Selenium"


def ensure_evid_dir() -> Path:
    EVIDENCIAS.mkdir(parents=True, exist_ok=True)
    return EVIDENCIAS


def _status_label(status: str) -> str:
    return {
        "passed": "APROBADO",
        "failed": "FALLIDO",
        "skipped": "OMITIDO",
    }.get(status, status.upper())


def write_reports(base_url: str, results: list[dict]) -> tuple[Path, Path, Path]:
    evid = ensure_evid_dir()
    enriched: list[dict] = []
    for r in results:
        raw_id = r.get("id", r.get("name", ""))
        case_id = case_id_from_node_name(raw_id)
        meta = enrich_test(
            case_id,
            status=r.get("status", ""),
            steps=r.get("steps", []),
            error=r.get("error", ""),
        )
        row = {**r, **meta, "id": case_id}
        row["evidencia_captura_final"] = Path(r["screenshot"]).name if r.get("screenshot") else "—"
        row["evidencia_pasos_n"] = len(r.get("step_screenshots", []))
        row["descripcion_resultados"] = resumen_resultado_natural(row)
        row["etiqueta_ejecucion"] = _etiqueta_ejecucion(row)
        if "[" in raw_id and case_id == "AUTH-05":
            row["titulo"] = f"{meta.get('titulo', case_id)} — {raw_id.split('[')[-1].rstrip(']')}"
        if meta.get("cp") and not row.get("cp"):
            row["cp"] = meta["cp"]
        enriched.append(row)

    passed = sum(1 for r in enriched if r.get("status") == "passed")
    failed = sum(1 for r in enriched if r.get("status") == "failed")
    skipped = sum(1 for r in enriched if r.get("status") == "skipped")
    total_ms = sum(r.get("duration_ms", 0) for r in enriched)
    pass_rate = round(100.0 * passed / len(enriched), 1) if enriched else 0.0

    payload = {
        "documento": "Reporte de ejecución Selenium BDD — EV56-11",
        "responsable": "Nicolás Barra",
        "proyecto": "Cuidarte+",
        "suite": "Gherkin (pytest-bdd) + Selenium 4 + POM",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "generated_at_local": datetime.now().strftime("%d-%m-%Y %H:%M"),
        "base_url": base_url,
        "resumen": {
            "escenarios_total": len(enriched),
            "aprobados": passed,
            "fallidos": failed,
            "omitidos": skipped,
            "tasa_exito_porcentaje": pass_rate,
            "duracion_total_ms": total_ms,
            "duracion_total_minutos": round(total_ms / 60000, 2),
        },
        "totals": {
            "total": len(enriched),
            "passed": passed,
            "failed": failed,
            "skipped": skipped,
        },
        "tests": enriched,
    }

    json_path = evid / "EV56-11-report.json"
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    txt_path = evid / "EV56-11-suite-output.txt"
    txt_path.write_text(_build_txt(payload), encoding="utf-8")

    md_path = evid / "EV56-11-REPORTE_DETALLADO.md"
    md_path.write_text(_build_markdown(payload), encoding="utf-8")

    return json_path, txt_path, md_path


def _build_txt(payload: dict) -> str:
    s = payload["resumen"]
    lines = [
        "=" * 72,
        "REPORTE DE EJECUCION — SELENIUM GHERKIN (EV56-11)",
        "=" * 72,
        f"Proyecto:        {payload.get('proyecto')}",
        f"Responsable:     {payload.get('responsable')}",
        f"Fecha (local):   {payload.get('generated_at_local')}",
        f"URL bajo prueba: {payload.get('base_url')}",
        "",
        "--- RESUMEN ---",
        f"Escenarios:      {s['escenarios_total']}",
        f"Aprobados:       {s['aprobados']}",
        f"Fallidos:        {s['fallidos']}",
        f"Omitidos:        {s['omitidos']}",
        f"Tasa de exito:   {s['tasa_exito_porcentaje']}%",
        f"Duracion:        {s['duracion_total_minutos']} min ({s['duracion_total_ms']} ms)",
        "",
        "--- DETALLE POR ESCENARIO ---",
    ]
    for i, r in enumerate(payload["tests"], 1):
        lines.append("")
        lines.append(f"{i}. [{_status_label(r.get('status', ''))}] {r.get('id', '')} — {r.get('titulo', '')}")
        lines.append(f"   Caso de prueba (CP): {r.get('cp', '—')}")
        lines.append(f"   Feature:             {r.get('feature_file', '—')}")
        lines.append(f"   Criticidad:          {r.get('criticidad', '—')}")
        lines.append(f"   Datos de prueba:     {r.get('datos_prueba', '—')}")
        lines.append(f"   Resultado esperado:  {r.get('resultado_esperado', '—')}")
        lines.append(f"   Resultado obtenido:  {r.get('resultado_obtenido', '—')}")
        lines.append(f"   Criterio aprobacion: {r.get('criterio_aprobacion', '—')}")
        if r.get("observacion"):
            lines.append(f"   Observacion:         {r.get('observacion')}")
        lines.append(f"   Duracion:            {r.get('duration_ms', 0)} ms")
        if r.get("steps"):
            lines.append("   Pasos ejecutados:")
            for step in r["steps"]:
                lines.append(f"     • {step}")
        if r.get("screenshot"):
            lines.append(f"   Captura final:       {Path(r['screenshot']).name}")
        if r.get("step_screenshots"):
            lines.append(f"   Capturas por paso:   {len(r['step_screenshots'])} archivo(s) en Evidencias/Selenium/steps/")
        if r.get("error"):
            lines.append(f"   Error:               {r['error'][:200]}...")
    lines.append("")
    lines.append("Fin del reporte.")
    return "\n".join(lines)


def _build_markdown(payload: dict) -> str:
    s = payload["resumen"]
    md = [
        "# Reporte detallado — Suite Selenium Gherkin (EV56-11)",
        "",
        "## 1. Identificación",
        "",
        "| Campo | Valor |",
        "|-------|-------|",
        f"| Proyecto | {payload.get('proyecto')} |",
        f"| Responsable | {payload.get('responsable')} |",
        f"| Evaluación | EV5-6 (MITIGAR) · tarea EV56-11 |",
        f"| Tecnología | {payload.get('suite')} |",
        f"| Fecha y hora (local) | {payload.get('generated_at_local')} |",
        f"| URL frontend | {payload.get('base_url')} |",
        "",
        "## 2. Resumen ejecutivo",
        "",
        "Este reporte resume la ejecución automatizada de escenarios Gherkin sobre la "
        "interfaz de Cuidarte+. Cada fila incluye trazabilidad al caso de prueba (CP), "
        "descripción del comportamiento esperado, resultado y enlaces a capturas.",
        "",
        "| Indicador | Valor | Interpretación |",
        "|-----------|-------|----------------|",
        f"| Escenarios ejecutados | {s['escenarios_total']} | Total de escenarios BDD en la corrida |",
        f"| Aprobados | {s['aprobados']} | Cumplieron aserciones UI |",
        f"| Fallidos | {s['fallidos']} | Requieren corrección o INC abierto |",
        f"| Omitidos | {s['omitidos']} | No ejecutados en esta corrida |",
        f"| Tasa de éxito | **{s['tasa_exito_porcentaje']}%** | KPI para §5 del informe EP5 |",
        f"| Duración total | **{s['duracion_total_minutos']} min** | Tiempo sumado de escenarios |",
        "",
        "### 2.1 Conclusión general de los resultados",
        "",
        (
            f"Se ejecutaron **{s['escenarios_total']}** escenarios sobre la interfaz web. "
            f"**{s['aprobados']}** finalizaron **APROBADOS**, "
            f"**{s['fallidos']}** fallidos y **{s['omitidos']}** omitidos, "
            f"con una tasa de éxito del **{s['tasa_exito_porcentaje']}%**. "
            "La sección 4 resume, en lenguaje natural, lo observado en cada escenario."
        ),
        "",
        "## 3. Tabla de resultados por escenario",
        "",
        "| ID | Título | CP | Estado ejecución | Resultado esperado (resumen) | Resultado obtenido (resumen) | ms | Captura |",
        "|----|--------|-----|------------------|------------------------------|------------------------------|-----|---------|",
    ]
    for r in payload["tests"]:
        shot = Path(r["screenshot"]).name if r.get("screenshot") else "—"
        esp = (r.get("resultado_esperado", "") or "")[:70].replace("|", "/") + "…"
        obt = (r.get("resultado_obtenido", "") or "")[:70].replace("|", "/") + "…"
        md.append(
            f"| {r.get('id', '')} | {r.get('titulo', '')} | {r.get('cp', '')} | "
            f"{_status_label(r.get('status', ''))} | {esp} | {obt} | "
            f"{r.get('duration_ms', 0)} | `{shot}` |"
        )
    md.extend(
        [
            "",
            "## 4. Resumen de resultados (lenguaje natural)",
            "",
            "Síntesis de lo que se observó en la interfaz en esta corrida. "
            "El detalle técnico, pasos y capturas están en la sección 5.",
            "",
            "| Escenario | CP | Conclusión |",
            "|-----------|-----|------------|",
        ]
    )
    for r in payload["tests"]:
        etiqueta = r.get("etiqueta_ejecucion", r.get("id", ""))
        veredicto = _status_label(r.get("status", ""))
        resumen = (r.get("descripcion_resultados", "—") or "—").replace("|", "/")
        md.append(f"| {etiqueta} | {r.get('cp', '')} | {resumen} ({veredicto}) |")
    md.extend(["",])
    md.extend(
        [
            "## 5. Ficha técnica por escenario",
            "",
        ]
    )
    for r in payload["tests"]:
        md.append(f"### {r.get('id', '')} — {r.get('titulo', '')}")
        md.append("")
        md.append(f"- **Estado:** {_status_label(r.get('status', ''))}")
        md.append(f"- **Caso de prueba:** {r.get('cp', '—')}")
        md.append(f"- **Feature:** `{r.get('feature_file', '—')}`")
        md.append(f"- **Precondición:** {r.get('precondicion', '—')}")
        md.append(f"- **Objetivo / qué valida:** {r.get('descripcion', '—')}")
        md.append(f"- **Datos de prueba:** {r.get('datos_prueba', '—')}")
        md.append(f"- **Resultado esperado:** {r.get('resultado_esperado', '—')}")
        md.append(f"- **Resultado obtenido:** {r.get('resultado_obtenido', '—')}")
        md.append(f"- **Criterio de aprobación:** {r.get('criterio_aprobacion', '—')}")
        if r.get("observacion"):
            md.append(f"- **Observación:** {r.get('observacion')}")
        md.append(f"- **Duración:** {r.get('duration_ms', 0)} ms")
        if r.get("steps"):
            md.append("- **Secuencia registrada:**")
            for i, step in enumerate(r["steps"], 1):
                md.append(f"  {i}. {step}")
        if r.get("screenshot"):
            md.append(f"- **Evidencia gráfica:** `Evidencias/Selenium/{Path(r['screenshot']).name}`")
        if r.get("step_screenshots"):
            md.append(
                f"- **Capturas intermedias:** {len(r['step_screenshots'])} imágenes en "
                "`Evidencias/Selenium/steps/` (una por paso Gherkin)."
            )
        if r.get("error"):
            md.append(f"- **Detalle de fallo:**")
            md.append("```")
            md.append(r["error"][:1200])
            md.append("```")
        md.append("")
    md.extend(
        [
            "## 6. Archivos anexos",
            "",
            "| Archivo | Uso |",
            "|---------|-----|",
            "| `EV56-11-report.html` | Reporte pytest-html (autocontenido) |",
            "| `EV56-11-report.json` | Datos estructurados para gráficos / Ninna |",
            "| `INFORME_SELENIUM_AUTO.html` | Vista consolidada para exportar a PDF |",
            "| `Informe_Seccion5_2_Selenium_Gherkin.md` | Texto para pegar en informe DUOC |",
            "",
            "## 7. Nota de trazabilidad",
            "",
            "Los escenarios UI **no sustituyen** las pruebas API de mitigación (p. ej. CP-07 / INC-03). "
            "Consultar además `Evidencias/CP-07/retest-api-output.txt` y `REPORTE_CP07_API.md`.",
            "",
        ]
    )
    return "\n".join(md)
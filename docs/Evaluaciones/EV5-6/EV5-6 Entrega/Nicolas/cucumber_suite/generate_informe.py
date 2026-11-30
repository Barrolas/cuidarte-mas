#!/usr/bin/env python3
"""Informes legibles post-ejecución: HTML, §5.2 DUOC, bitácora, CP-07."""
from __future__ import annotations

import json
import html
import re
from datetime import datetime, timezone
from pathlib import Path

from coverage_matrix import html_cobertura, markdown_cobertura
from reporting import _build_markdown
from scenario_catalog import enrich_test, resumen_resultado_natural, _etiqueta_ejecucion

NICOLAS = Path(__file__).resolve().parent.parent
EVID = NICOLAS / "Evidencias" / "Selenium"
JSON_PATH = EVID / "EV56-11-report.json"
INFORME_MD = NICOLAS / "Informe_Seccion5_2_Selenium_Gherkin.md"
INFORME_HTML = EVID / "INFORME_SELENIUM_AUTO.html"
CP07_MD = NICOLAS / "Evidencias" / "CP-07" / "REPORTE_CP07_API.md"
CP07_LOG = NICOLAS / "Evidencias" / "CP-07" / "retest-api-output.txt"


def _label(status: str) -> str:
    return {
        "passed": "Aprobado",
        "failed": "Fallido",
        "skipped": "Omitido",
    }.get(status, status)


def load_payload() -> dict:
    if not JSON_PATH.is_file():
        raise SystemExit(f"No existe {JSON_PATH}. Ejecuta pytest primero.")
    return json.loads(JSON_PATH.read_text(encoding="utf-8"))


def _test_informe(t: dict) -> dict:
    """Fusiona catálogo + corrida y narrativa actual (ignora texto antiguo en JSON)."""
    sid = t.get("id", "")
    meta = enrich_test(
        sid,
        t.get("status", "passed"),
        t.get("steps") or [],
        t.get("error") or "",
    )
    merged = {**meta, **t}
    merged["resultado_obtenido"] = meta["resultado_obtenido"]
    merged["descripcion_resultados"] = resumen_resultado_natural(merged)
    merged["etiqueta_ejecucion"] = _etiqueta_ejecucion(merged)
    return merged


def _gallery_id(etiqueta: str, fallback: str) -> str:
    base = (etiqueta or fallback or "caso").strip()
    slug = re.sub(r"[^\w\-]+", "-", base, flags=re.UNICODE).strip("-")
    return slug or "caso"


def _thumb_img(
    gallery: list, gallery_id: str, src: str, caption: str, style: str
) -> str:
    idx = len(gallery)
    gallery.append({"src": src, "caption": caption})
    return (
        f'<img class="evidencia-thumb" src="{html.escape(src)}" alt="{html.escape(caption)}" '
        f'data-gallery-id="{html.escape(gallery_id, quote=True)}" data-idx="{idx}" '
        f'title="Clic para ampliar" style="{style};cursor:pointer"/>'
    )


def write_html(payload: dict) -> None:
    res = payload.get("resumen", payload.get("totals", {}))
    tests = [_test_informe(t) for t in payload.get("tests", [])]
    filas_resumen = []
    blocks = []
    galleries: dict[str, list[dict[str, str]]] = {}
    total_imagenes = 0
    for t in tests:
        status = t.get("status", "")
        color = "#1b5e20" if status == "passed" else "#b71c1c" if status == "failed" else "#616161"
        sid = t.get("id", "")
        etiqueta = t.get("etiqueta_ejecucion", t.get("id", ""))
        gallery_id = _gallery_id(etiqueta, sid)
        case_gallery: list[dict[str, str]] = []
        shot = t.get("screenshot", "")
        img_main = ""
        if shot and Path(shot).is_file():
            name = Path(shot).name
            img_main = (
                f'<p><strong>Captura final</strong> (clic para ampliar):<br/>'
                f'{_thumb_img(case_gallery, gallery_id, name, f"{etiqueta} — captura final", "max-width:100%;max-height:360px;border:1px solid #ccc")}</p>'
            )
        steps_html = "<ul>"
        for step in t.get("steps", []) or ["(pasos no registrados en esta corrida)"]:
            steps_html += f"<li>{html.escape(step)}</li>"
        steps_html += "</ul>"
        thumbs = ""
        for sp in t.get("step_screenshots", []):
            if Path(sp).is_file():
                fn = Path(sp).name
                rel = f"steps/{fn}"
                cap = f"{etiqueta} — paso: {fn}"
                thumbs += _thumb_img(
                    case_gallery,
                    gallery_id,
                    rel,
                    cap,
                    "max-width:140px;margin:4px;border:1px solid #ddd",
                )
        galleries[gallery_id] = case_gallery
        total_imagenes += len(case_gallery)
        narr = t.get("descripcion_resultados", "").replace("**", "")
        filas_resumen.append(
            f"<tr><td><strong>{html.escape(etiqueta)}</strong></td>"
            f"<td>{html.escape(str(t.get('cp','')))}</td>"
            f"<td>{html.escape(_label(status))}</td>"
            f"<td>{html.escape(narr)}</td></tr>"
        )
        blocks.append(
            f"""
<section class="evidencia-caso" data-gallery-id="{html.escape(gallery_id, quote=True)}" style="margin-bottom:28px;border:1px solid #e0e0e0;padding:16px;border-radius:6px">
  <h2 style="margin-top:0;color:{color}">{html.escape(etiqueta)} — {html.escape(t.get('titulo', t.get('name','')))}</h2>
  <h3 style="color:#1565c0;margin-top:0">Identificación y diseño</h3>
  <table style="width:100%;border-collapse:collapse;margin-bottom:12px">
    <tr><td style="width:180px;font-weight:bold">Estado</td><td>{html.escape(_label(status))}</td></tr>
    <tr><td style="font-weight:bold">Caso de prueba (CP)</td><td>{html.escape(str(t.get('cp','—')))}</td></tr>
    <tr><td style="font-weight:bold">Criticidad</td><td>{html.escape(str(t.get('criticidad','—')))}</td></tr>
    <tr><td style="font-weight:bold">Feature Gherkin</td><td><code>{html.escape(str(t.get('feature_file','—')))}</code></td></tr>
    <tr><td style="font-weight:bold">Precondición</td><td>{html.escape(str(t.get('precondicion','—')))}</td></tr>
    <tr><td style="font-weight:bold">Objetivo de la prueba</td><td>{html.escape(str(t.get('descripcion','—')))}</td></tr>
    <tr><td style="font-weight:bold">Datos de prueba</td><td>{html.escape(str(t.get('datos_prueba','—')))}</td></tr>
    <tr><td style="font-weight:bold">Duración</td><td>{t.get('duration_ms',0)} ms</td></tr>
  </table>
  <h3 style="color:#1565c0">Resultados</h3>
  <div style="background:#f5f9ff;border-left:4px solid #1565c0;padding:12px 16px;margin-bottom:16px">
    <p style="margin:0"><strong>Qué se obtuvo:</strong> {html.escape(narr)}</p>
  </div>
  <table style="width:100%;border-collapse:collapse;margin-bottom:12px">
    <tr><td style="width:180px;font-weight:bold">Resultado esperado</td><td>{html.escape(str(t.get('resultado_esperado','—')))}</td></tr>
    <tr><td style="font-weight:bold">Resultado obtenido</td><td>{html.escape(str(t.get('resultado_obtenido','—')))}</td></tr>
    <tr><td style="font-weight:bold">Criterio de aprobación</td><td>{html.escape(str(t.get('criterio_aprobacion','—')))}</td></tr>
    <tr><td style="font-weight:bold">Evidencia captura final</td><td><code>{html.escape(str(t.get('evidencia_captura_final', Path(shot).name if shot else '—')))}</code></td></tr>
    <tr><td style="font-weight:bold">Capturas por paso</td><td>{t.get('evidencia_pasos_n', len(t.get('step_screenshots',[])))} archivo(s) en <code>steps/</code></td></tr>
    {f'<tr><td style="font-weight:bold">Observación</td><td>{html.escape(str(t.get("observacion","")))}</td></tr>' if t.get('observacion') else ''}
  </table>
  <h3>Ejecución (pasos)</h3>
  {steps_html}
  {img_main}
  {f'<div><strong>Capturas por paso:</strong><br/>{thumbs}</div>' if thumbs else ''}
</section>"""
        )
    galleries_json = json.dumps(galleries, ensure_ascii=False).replace("<", "\\u003c")
    resumen = payload.get("resumen", {})
    cobertura_html = html_cobertura(payload)
    doc = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"/>
<title>Informe de evidencias Selenium — EV56-11</title>
<style>
body {{ font-family: 'Segoe UI', Arial, sans-serif; margin: 32px; color: #212121; line-height: 1.55; max-width: 1100px; }}
h1 {{ font-size: 1.6rem; border-bottom: 2px solid #1565c0; padding-bottom: 8px; }}
table.resumen td, table.resumen th {{ border: 1px solid #ccc; padding: 8px 12px; }}
table.resumen th {{ background: #e3f2fd; text-align: left; }}
.evidencia-thumb:hover {{ outline: 2px solid #1565c0; box-shadow: 0 2px 8px rgba(0,0,0,.15); }}
.lightbox {{
  display: none; position: fixed; inset: 0; z-index: 9999;
  background: rgba(0,0,0,.88); align-items: center; justify-content: center;
  flex-direction: column; padding: 24px; box-sizing: border-box;
}}
.lightbox.open {{ display: flex; }}
.lightbox img#lb-img {{
  max-width: min(95vw, 1400px); max-height: 78vh; object-fit: contain;
  border: 2px solid #fff; border-radius: 4px; background: #111;
}}
.lb-caption {{ color: #eee; margin-top: 12px; max-width: 90vw; text-align: center; font-size: 0.95rem; }}
.lb-counter {{ color: #aaa; margin-top: 6px; font-size: 0.85rem; }}
.lb-btn {{
  position: fixed; background: rgba(255,255,255,.15); color: #fff; border: none;
  font-size: 1.5rem; padding: 12px 16px; cursor: pointer; border-radius: 4px;
  user-select: none;
}}
.lb-btn:hover {{ background: rgba(255,255,255,.3); }}
.lb-close {{ top: 16px; right: 20px; font-size: 2rem; line-height: 1; padding: 4px 12px; }}
.lb-prev {{ left: 16px; top: 50%; transform: translateY(-50%); }}
.lb-next {{ right: 16px; top: 50%; transform: translateY(-50%); }}
</style></head><body>
<h1>Informe de ejecución automatizada — Cuidarte+ (EV56-11)</h1>
<p><strong>Responsable:</strong> Nicolás Barra · <strong>Proyecto:</strong> Cuidarte+ ·
<strong>Evaluación:</strong> EV5-6 MITIGAR</p>
<p><strong>Generado:</strong> {html.escape(datetime.now().strftime('%d-%m-%Y %H:%M'))}</p>
<p><strong>Descripción:</strong> Documento consolidado para lectura humana. Incluye tablas de resumen,
descripción explícita de cada escenario Gherkin, secuencia de pasos y capturas de pantalla
generadas automáticamente durante la ejecución Selenium.</p>
<h2>Resumen de la corrida</h2>
<table class="resumen">
<tr><th>Indicador</th><th>Valor</th><th>Significado</th></tr>
<tr><td>URL probada</td><td>{html.escape(payload.get('base_url',''))}</td><td>Frontend bajo prueba</td></tr>
<tr><td>Escenarios totales</td><td>{resumen.get('escenarios_total', resumen.get('total',0))}</td><td>Escenarios BDD ejecutados</td></tr>
<tr><td>Aprobados</td><td>{resumen.get('aprobados', resumen.get('passed',0))}</td><td>Cumplieron criterios UI</td></tr>
<tr><td>Fallidos</td><td>{resumen.get('fallidos', resumen.get('failed',0))}</td><td>Requieren análisis</td></tr>
<tr><td>Tasa de éxito</td><td>{resumen.get('tasa_exito_porcentaje','—')}%</td><td>KPI §5 informe DUOC</td></tr>
<tr><td>Duración total</td><td>{resumen.get('duracion_total_minutos','—')} min</td><td>Suma de escenarios</td></tr>
</table>
<h2>Resumen de resultados</h2>
<p>Lo que se vio en la aplicación en esta ejecución, en palabras simples. Las capturas más abajo lo respaldan.</p>
<table class="resumen" style="margin-bottom:24px">
<tr><th>Escenario</th><th>CP</th><th>Estado</th><th>Qué ocurrió</th></tr>
{''.join(filas_resumen)}
</table>
{cobertura_html}
<h2>Detalle por escenario</h2>
{''.join(blocks)}
<p style="margin-top:32px;font-size:0.9rem;color:#555">
Exporte este archivo a PDF desde el navegador (Imprimir → Guardar como PDF) para anexarlo al informe EP5.
Archivo Markdown hermano: <code>EV56-11-REPORTE_DETALLADO.md</code>.
Clic en una captura para ampliar; el carrusel (← →) recorre solo las imágenes de ese escenario ({total_imagenes} capturas en total).
</p>
<div id="lightbox" class="lightbox" role="dialog" aria-modal="true" aria-label="Visor de evidencias">
  <button type="button" class="lb-btn lb-close" id="lb-close" title="Cerrar (Esc)">×</button>
  <button type="button" class="lb-btn lb-prev" id="lb-prev" title="Anterior">‹</button>
  <button type="button" class="lb-btn lb-next" id="lb-next" title="Siguiente">›</button>
  <img id="lb-img" src="" alt="Evidencia ampliada"/>
  <p class="lb-caption" id="lb-caption"></p>
  <p class="lb-counter" id="lb-counter"></p>
</div>
<script type="application/json" id="galleries-data">{galleries_json}</script>
<script>
(function () {{
  const GALLERIES = JSON.parse(document.getElementById('galleries-data').textContent);
  const box = document.getElementById('lightbox');
  const img = document.getElementById('lb-img');
  const cap = document.getElementById('lb-caption');
  const ctr = document.getElementById('lb-counter');
  const btnPrev = document.getElementById('lb-prev');
  const btnNext = document.getElementById('lb-next');
  let active = [];
  let cur = 0;
  function setNavVisible(on) {{
    const disp = on ? '' : 'none';
    btnPrev.style.display = disp;
    btnNext.style.display = disp;
  }}
  function show(i) {{
    if (!active.length) return;
    cur = (i + active.length) % active.length;
    const item = active[cur];
    img.src = item.src;
    img.alt = item.caption;
    cap.textContent = item.caption;
    ctr.textContent = (cur + 1) + ' / ' + active.length + ' (este escenario)';
    setNavVisible(active.length > 1);
  }}
  function open(galleryId, i) {{
    active = GALLERIES[galleryId] || [];
    if (!active.length) return;
    show(i);
    box.classList.add('open');
    document.body.style.overflow = 'hidden';
  }}
  function close() {{
    box.classList.remove('open');
    document.body.style.overflow = '';
    img.src = '';
    active = [];
  }}
  document.querySelectorAll('.evidencia-thumb').forEach(function (el) {{
    el.addEventListener('click', function () {{
      const gid = el.getAttribute('data-gallery-id');
      const idx = parseInt(el.getAttribute('data-idx'), 10);
      open(gid, idx);
    }});
  }});
  document.getElementById('lb-close').addEventListener('click', close);
  document.getElementById('lb-prev').addEventListener('click', function () {{ show(cur - 1); }});
  document.getElementById('lb-next').addEventListener('click', function () {{ show(cur + 1); }});
  box.addEventListener('click', function (e) {{ if (e.target === box) close(); }});
  document.addEventListener('keydown', function (e) {{
    if (!box.classList.contains('open') || !active.length) return;
    if (e.key === 'Escape') close();
    if (active.length > 1 && e.key === 'ArrowLeft') show(cur - 1);
    if (active.length > 1 && e.key === 'ArrowRight') show(cur + 1);
  }});
}})();
</script>
</body></html>"""
    INFORME_HTML.write_text(doc, encoding="utf-8")


def write_informe_duoc(payload: dict) -> None:
    res = payload.get("resumen", {})
    fecha = payload.get("generated_at_local", datetime.now().strftime("%d-%m-%Y %H:%M"))
    lines = [
        "# §5.2 — Pruebas automatizadas de interfaz (Selenium + Gherkin)",
        "",
        "> **Uso:** copiar al informe `EP5_ISY1102_Estudiante_Formato_Informe.docx` (sección 5.2). "
        "Fuente generada automáticamente tras EV56-11.",
        "",
        "## 5.2.1 Objetivo",
        "",
        "Validar en la capa de presentación que los flujos críticos de **Cuidarte+** "
        "(autenticación, control de acceso por rol, pacientes, exámenes y resultados del paciente) "
        "se comportan según los casos de prueba del encargo, usando **BDD** (Gherkin + pytest-bdd) "
        "y **Selenium 4** con Page Object Model.",
        "",
        "## 5.2.2 Alcance y ambiente",
        "",
        "| Elemento | Detalle |",
        "|----------|---------|",
        f"| Fecha de ejecución | {fecha} |",
        f"| Frontend | {payload.get('base_url', 'http://localhost:3333')} |",
        "| API (complemento) | http://localhost:4444 |",
        "| Datos | Usuarios seed de laboratorio (sin datos reales) |",
        "| Herramientas | pytest-bdd, Chrome headless, webdriver-manager |",
        "| Estándares | ISO/IEC 29119, 25010; controles de sesión (27001) |",
        "",
        "## 5.2.3 Resumen de resultados",
        "",
        "| Métrica | Valor | Comentario |",
        "|---------|-------|------------|",
        f"| Escenarios ejecutados | {res.get('escenarios_total', '—')} | Incluye esquema AUTH-05 (3 roles) |",
        f"| Aprobados | {res.get('aprobados', '—')} | Aserciones UI satisfechas |",
        f"| Fallidos | {res.get('fallidos', '—')} | Ver detalle y capturas |",
        f"| Tasa de éxito | {res.get('tasa_exito_porcentaje', '—')}% | Indicador para dashboard Ninna |",
        f"| Duración total | {res.get('duracion_total_minutos', '—')} minutos | Suma de tiempos por escenario |",
        "",
    ]
    lines.extend(markdown_cobertura(payload).splitlines())
    lines.extend(
        [
            "",
            "## 5.2.4 Matriz de escenarios (trazabilidad)",
            "",
            "| ID | Título | CP | Estado | Resultado esperado | Resultado obtenido | ms | Evidencia |",
            "|----|--------|-----|--------|--------------------|--------------------|-----|-----------|",
        ]
    )
    tests_prep = [_test_informe(t) for t in payload.get("tests", [])]
    for t in tests_prep:
        shot = Path(t["screenshot"]).name if t.get("screenshot") else "—"
        lines.append(
            f"| {t.get('id', '')} | {t.get('titulo', '')} | {t.get('cp', '')} | "
            f"{_label(t.get('status', ''))} | {(t.get('resultado_esperado','') or '')[:80]} | "
            f"{(t.get('resultado_obtenido','') or '')[:80]}… | "
            f"{t.get('duration_ms', 0)} | `Evidencias/Selenium/{shot}` |"
        )
    lines.extend(
        [
            "",
            "## 5.2.5 Resumen de resultados (lenguaje natural)",
            "",
            "Tabla sintética para el informe. El detalle técnico queda en evidencias y en la ficha de cada escenario.",
            "",
            "| Escenario | CP | Estado | Qué se observó |",
            "|-----------|-----|--------|----------------|",
        ]
    )
    for t in tests_prep:
        etiqueta = t.get("etiqueta_ejecucion", t.get("id", ""))
        obs = (t.get("descripcion_resultados", "—") or "—").replace("|", "/")
        lines.append(
            f"| {etiqueta} | {t.get('cp', '')} | {_label(t.get('status', ''))} | {obs} |"
        )
    lines.extend(["",])
    lines.extend(
        [
            "## 5.2.6 Ficha técnica por escenario",
            "",
        ]
    )
    for t in tests_prep:
        lines.append(f"### {t.get('id')} — {t.get('titulo', '')}")
        lines.append("")
        lines.append(f"- **Estado de ejecución:** {_label(t.get('status', ''))}")
        lines.append(f"- **CP asociado:** {t.get('cp', '—')}")
        lines.append(f"- **Qué se validó:** {t.get('descripcion', '—')}")
        lines.append(f"- **Precondición:** {t.get('precondicion', '—')}")
        lines.append(f"- **Datos de prueba:** {t.get('datos_prueba', '—')}")
        lines.append(f"- **Resultado esperado:** {t.get('resultado_esperado', '—')}")
        lines.append(f"- **Resultado obtenido:** {t.get('resultado_obtenido', '—')}")
        lines.append(f"- **Criterio de aprobación:** {t.get('criterio_aprobacion', '—')}")
        if t.get("observacion"):
            lines.append(f"- **Observación:** {t.get('observacion')}")
        if t.get("steps"):
            lines.append("- **Pasos (log):** " + "; ".join(t["steps"]))
        lines.append("")
    lines.extend(
        [
            "## 5.2.7 Complemento API (CP-07 / INC-03)",
            "",
            "La revocación de token **no** se infiere solo de la UI. Ver reporte API:",
            "`Evidencias/CP-07/REPORTE_CP07_API.md` y log `retest-api-output.txt`.",
            "",
            "## 5.2.8 Conclusión",
            "",
            f"La corrida EV56-11 obtuvo {res.get('aprobados', '—')} escenarios aprobados de "
            f"{res.get('escenarios_total', '—')} ({res.get('tasa_exito_porcentaje', '—')}% de éxito en UI). "
            "Las evidencias gráficas y el reporte consolidado se encuentran en "
            "`Evidencias/Selenium/` (`INFORME_SELENIUM_AUTO.html`, `EV56-11-REPORTE_DETALLADO.md`).",
            "",
            "## 5.2.9 Anexos recomendados",
            "",
            "| Anexo | Ruta |",
            "|-------|------|",
            "| Reporte HTML autocontenido | `Evidencias/Selenium/EV56-11-report.html` |",
            "| Informe visual para PDF | `Evidencias/Selenium/INFORME_SELENIUM_AUTO.html` |",
            "| Reporte narrativo Markdown | `Evidencias/Selenium/EV56-11-REPORTE_DETALLADO.md` |",
            "| Datos JSON (KPI) | `Evidencias/Selenium/EV56-11-report.json` |",
        ]
    )
    INFORME_MD.write_text("\n".join(lines), encoding="utf-8")


def write_cp07_report() -> None:
    CP07_MD.parent.mkdir(parents=True, exist_ok=True)
    log_text = CP07_LOG.read_text(encoding="utf-8", errors="replace") if CP07_LOG.is_file() else "(sin log)"
    estado = "FALLIDO — INC-03 abierto"
    interpretacion = (
        "El endpoint de logout no está disponible (404) o no revoca el token. "
        "El escenario Selenium AUTH-03 puede aprobarse en UI mientras CP-07 API sigue fallando."
    )
    if "[OK] Tras logout" in log_text:
        estado = "APROBADO — INC-03 mitigado en API"
        interpretacion = "Tras logout, GET /examenes con token previo retorna 401."
    elif "[OK] Login" in log_text and "FALLA-INC-03" in log_text:
        estado = "FALLIDO — logout no implementado"
    md = f"""# Reporte CP-07 — Sesión y token (API)

## 1. Propósito de la prueba

Verificar **INC-03**: al cerrar sesión, el token JWT anterior **no** debe autorizar nuevas peticiones REST.

| Campo | Valor |
|-------|-------|
| Caso de prueba | CP-07 |
| Incidente | INC-03 |
| Capa | API (`http://localhost:4444`) |
| Script | `scripts/retest_cp07_api.ps1` |
| Relación UI | Escenario Gherkin AUTH-03 (logout en interfaz) |

## 2. Procedimiento ejecutado

1. POST `/autenticacion/login` con usuario `medico` / clave `medico`.
2. GET `/examenes` con header `Authorization: Bearer <token>` (esperado 200).
3. POST `/autenticacion/logout` (esperado implementado post-mitigación).
4. Repetir GET `/examenes` con el **mismo** token (esperado **401**).

## 3. Resultado observado

| Estado global | {estado} |
|---------------|----------|

### Interpretación

{interpretacion}

## 4. Log de ejecución (texto crudo)

```
{log_text.strip()}
```

## 5. Evidencia y siguiente paso

- Archivar capturas Postman en `Evidencias/CP-07/` al cerrar INC-03.
- Actualizar `Tabla_INC_Nicolas.md` y frase en `Informe_Seccion6_Remediaciones.md`.
"""
    CP07_MD.write_text(md, encoding="utf-8")


def patch_bitacora(payload: dict) -> None:
    bitacora = NICOLAS / "Bitacora_Ejecucion.md"
    if not bitacora.is_file():
        return
    res = payload.get("resumen", payload.get("totals", {}))
    fecha = datetime.now().strftime("%d-%m-%Y")
    line = (
        f"| {fecha} | EV56-11 Selenium | UI auto | "
        f"{res.get('aprobados', res.get('passed', 0))}/{res.get('escenarios_total', res.get('total', 0))} OK | "
        f"Evidencias/Selenium/EV56-11-REPORTE_DETALLADO.md | | "
        f"Informe auto HTML+MD; ver CP-07 API |"
    )
    text = bitacora.read_text(encoding="utf-8")
    marker = "| | EV56-11 Selenium | UI auto | | Evidencias/Selenium/EV56-11-* | | |"
    if marker in text:
        text = text.replace(marker, line)
    elif "EV56-11 Selenium" not in text.split("EV56-11")[0] if "EV56-11" in text else True:
        pass
    if "| | EV56-11 Selenium" in text:
        text = text.replace(marker, line)
    bitacora.write_text(text, encoding="utf-8")


def main() -> None:
    raw = load_payload()
    payload = {
        **raw,
        "tests": [_test_informe(t) for t in raw.get("tests", [])],
    }
    write_html(payload)
    write_informe_duoc(payload)
    (EVID / "EV56-11-REPORTE_DETALLADO.md").write_text(
        _build_markdown(payload), encoding="utf-8"
    )
    write_cp07_report()
    patch_bitacora(payload)
    print(f"HTML  -> {INFORME_HTML}")
    print(f"§5.2  -> {INFORME_MD}")
    print(f"CP-07 -> {CP07_MD}")
    print(f"Detalle -> {EVID / 'EV56-11-REPORTE_DETALLADO.md'}")


if __name__ == "__main__":
    main()
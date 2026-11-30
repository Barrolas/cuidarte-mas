# Carpeta Evidencias — Nicolás (EV5-6)

Estructura para lectura rápida en defensa e informe EP5.

## Documentos maestros (empezar aquí)

| Archivo | Contenido |
|---------|-----------|
| `Selenium/EV56-11-REPORTE_DETALLADO.md` | Narrativa + tablas por escenario (Markdown) |
| `Selenium/INFORME_SELENIUM_AUTO.html` | Mismo contenido en HTML (exportar a PDF) |
| `Selenium/EV56-11-suite-output.txt` | Resumen texto plano para bitácora |
| `CP-07/REPORTE_CP07_API.md` | CP-07 / INC-03 explicado con tablas |
| `../Informe_Seccion5_2_Selenium_Gherkin.md` | Texto listo §5.2 DUOC |

## Subcarpetas

| Carpeta | Qué guardar |
|---------|-------------|
| `Baseline/` | Capturas “antes” de mitigar (EV56-00) |
| `Selenium/` | Reportes pytest, PNG por escenario, `steps/` por paso Gherkin |
| `CP-07/` | Retest token post-logout (API) |
| `CP-08/` | Copias de capturas Selenium RBAC si aplica |
| `INC-01` … `INC-14` | Evidencia Postman/UI por incidente cerrado |
| `SQLMap/` | `EV56-12-sqlmap-output.txt` |
| `Wireshark/` | `.pcapng` + PNG redactados (EV56-16) |

## Regenerar informes tras una corrida

```powershell
cd ..\cucumber_suite
$env:SELENIUM_HEADLESS="1"
.\.venv\Scripts\python.exe -m pytest -v --html=..\Evidencias\Selenium\EV56-11-report.html --self-contained-html
.\.venv\Scripts\python.exe .\generate_informe.py
```
# Suite BDD: Gherkin + Cucumber + Selenium (EV56-11)

Pruebas UI de **Cuidarte+** con enfoque **Behavior-Driven Development**:

1. **Gherkin** (`features/*.feature`): qué se prueba, en lenguaje de negocio (español).
2. **Cucumber** en Python via **pytest-bdd**: enlaza cada paso del `.feature` con código (glue).
3. **Selenium 4 + Page Object Model** (`pages/`): único lugar con localizadores, esperas explícitas (`WebDriverWait`) y acciones de navegador.

En el ecosistema Python, **pytest-bdd** implementa el mismo contrato que **cucumber-java** (features, glue, tags, hooks); no hace falta Java si el proyecto ya es Selenium/Python.

## Buenas prácticas aplicadas

| Capa | Responsabilidad |
|------|-----------------|
| `features/` | Escenarios y reglas de negocio; sin detalles técnicos |
| `step_defs/common_steps.py` | Pasos `@given` / `@when` / `@then`; delegan al contexto `world` |
| `conftest.py` (`aislamiento_por_escenario`) | Antes de cada escenario: cookies limpias + URL base |
| `pages/` | Selectores y sincronización Selenium |
| `conftest.py` | Fixture `driver` (un Chrome por escenario), reportes y evidencias |

Los pasos **no** usan `find_element` directo; eso queda en el POM.

## Requisitos

- Docker Compose → FE `http://localhost:3333`, API `http://localhost:4444`
- Python 3.10+ y Chrome

## Instalación y ejecución

```powershell
cd "...\EV5-6 Entrega\Nicolas\cucumber_suite"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Raíz del repo:

```powershell
docker compose up -d --build
```

Suite completa (EV56-11):

```powershell
$env:SELENIUM_HEADLESS="1"
pytest -v --html=..\Evidencias\Selenium\EV56-11-report.html --self-contained-html
```

Filtros por tag (como `@smoke` en Cucumber):

```powershell
pytest -m smoke -v
pytest -m "AUTH and smoke" -v
```

## Evidencias (legibles para informe)

Tras `pytest`, se generan automáticamente:

| Archivo | Para quién lee |
|---------|----------------|
| `../Evidencias/Selenium/EV56-11-REPORTE_DETALLADO.md` | Narrativa + tablas + pasos numerados + qué valida cada escenario |
| `../Evidencias/Selenium/INFORME_SELENIUM_AUTO.html` | Misma información en HTML (exportar a PDF) |
| `../Informe_Seccion5_2_Selenium_Gherkin.md` | Texto §5.2 listo para Word DUOC |
| `../Evidencias/Selenium/EV56-11-suite-output.txt` | Resumen ASCII |
| `../Evidencias/Selenium/steps/*.png` | Captura **por cada paso** Gherkin (estilo Hites) |
| `../Evidencias/Selenium/AUTH-01-passed.png` | Captura final por escenario |

Comando manual del generador: `python generate_informe.py`

## Trazabilidad

| Feature | Escenarios | CP |
|---------|------------|-----|
| `auth.feature` | AUTH-01…03, AUTH-05 | CP-01, CP-07 |
| `registro.feature` | REG-01 | CP-09 |
| `rbac.feature` | RBAC-01…03 | CP-08, CP-12 |
| `pacientes.feature` | PAC-01…03 | CP-10 |
| `examenes.feature` | EXA-01…02 | CP-02, CP-11 |
| `examenes_delete.feature` | EXA-04 | CP-11 |
| `resultados.feature` | RES-01 | CP-12 |

Informe Duoc: ver `../Informe_Seccion5_2_Selenium_Gherkin.md`.
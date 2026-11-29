# 03 — Setup Selenium Gherkin (EV56-11)

Suite **BDD**: Gherkin + pytest-bdd (Cucumber) + Page Objects.

```powershell
cd "...\EV5-6 Entrega\Nicolas\cucumber_suite"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Con Docker arriba:

```powershell
$env:SELENIUM_HEADLESS="1"
pytest -v --html=..\Evidencias\Selenium\EV56-11-report.html --self-contained-html
```

**Salidas para el informe:**

- `Evidencias/Selenium/EV56-11-report.html`
- `Evidencias/Selenium/EV56-11-report.json`
- `Evidencias/Selenium/EV56-11-suite-output.txt`
- PNG por escenario (`AUTH-02-passed.png`, …)

**Texto informe:** completar [`Informe_Seccion5_2_Selenium_Gherkin.md`](./Informe_Seccion5_2_Selenium_Gherkin.md).

Detalle técnico: [`cucumber_suite/README.md`](./cucumber_suite/README.md).

**Orden recomendado:** ejecutar **después** de cerrar INC de auth/RBAC que afecten UI (al menos 01–03 y 05) para que AUTH-05 y RBAC reflejen mitigación.
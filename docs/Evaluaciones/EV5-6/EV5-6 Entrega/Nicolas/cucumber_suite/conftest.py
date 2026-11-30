from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages import (
    ExamenesPage,
    Layout,
    LoginPage,
    PacientesPage,
    RegisterPage,
    ResultadosPage,
)
from evidence import capture_step, case_id_from_node_name, copy_to_cp_folder
from reporting import ensure_evid_dir, write_reports

pytest_plugins = ["step_defs.common_steps"]

BASE_URL = os.environ.get("CUIDARTE_BASE_URL", "http://localhost:3333")
EVID = ensure_evid_dir()


@dataclass
class World:
    """Contexto del escenario: los pasos solo delegan aquí (glue), no usan Selenium crudo."""

    login: LoginPage
    layout: Layout
    pacientes: PacientesPage
    examenes: ExamenesPage
    resultados: ResultadosPage
    register: RegisterPage
    scratch: dict = field(default_factory=dict)


def pytest_configure(config):
    config._selenium_results = []


def pytest_sessionfinish(session, exitstatus):
    results = getattr(session.config, "_selenium_results", [])
    write_reports(BASE_URL, results)
    try:
        from generate_informe import main as gen_informe

        gen_informe()
    except Exception:
        pass


@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL


@pytest.fixture
def bdd_step_log(request, driver):
    log: list[str] = []
    shots: list[str] = []
    case_id = case_id_from_node_name(request.node.name)
    counter = {"n": 0}
    # Compartir con el hook de reporte (pytest-bdd no siempre enlaza el mismo fixture)
    driver._bdd_step_log = log  # type: ignore[attr-defined]
    driver._bdd_step_shots = shots  # type: ignore[attr-defined]

    def add(msg: str) -> None:
        log.append(msg)
        counter["n"] += 1
        path = capture_step(driver, case_id, counter["n"], msg)
        if path:
            shots.append(path)

    add.log = log  # type: ignore[attr-defined]
    add.shots = shots  # type: ignore[attr-defined]
    return add


@pytest.fixture
def driver():
    options = Options()
    if os.environ.get("SELENIUM_HEADLESS", "").lower() in {"1", "true", "yes"}:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,900")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-notifications")
    options.add_argument("--remote-allow-origins=*")
    drv = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )
    drv.implicitly_wait(0)
    yield drv
    drv.quit()


@pytest.fixture
def world(driver, base_url) -> World:
    return World(
        login=LoginPage(driver, base_url),
        layout=Layout(driver, base_url),
        pacientes=PacientesPage(driver, base_url),
        examenes=ExamenesPage(driver, base_url),
        resultados=ResultadosPage(driver, base_url),
        register=RegisterPage(driver, base_url),
        scratch={},
    )


@pytest.fixture(autouse=True)
def aislamiento_por_escenario(request, driver, base_url):
    """Equivalente @Before de Cucumber: un escenario, sesión limpia y URL base."""
    driver.delete_all_cookies()
    driver.get(base_url)
    yield
    rep = getattr(request.node, "rep_call", None)
    if rep is None or not rep.failed:
        return
    name = request.node.name[:80].replace(" ", "_")
    try:
        driver.save_screenshot(str(EVID / f"FAIL-{name}.png"))
    except Exception:
        pass


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        item.rep_call = report
    if report.when != "call":
        return

    drv = item.funcargs.get("driver")
    step_fn = item.funcargs.get("bdd_step_log")
    step_list = (
        getattr(drv, "_bdd_step_log", [])
        if drv is not None
        else (getattr(step_fn, "log", []) if step_fn else [])
    )
    duration_ms = int((report.duration or 0) * 1000)
    status = "passed" if report.passed else ("skipped" if report.skipped else "failed")

    case_id = _case_id_from_node(item)
    feature = ""
    fspath = getattr(item, "fspath", None)
    if fspath and "features" in str(fspath):
        feature = Path(str(fspath)).stem

    markers = {m.name for m in item.iter_markers()}
    cp = next(
        (
            m
            for m in (
                "CP-01",
                "CP-02",
                "CP-07",
                "CP-08",
                "CP-09",
                "CP-10",
                "CP-11",
                "CP-12",
            )
            if m in markers
        ),
        "",
    )

    screenshot = ""
    if drv is not None:
        safe_id = str(case_id).replace("/", "-")
        shot_name = f"{safe_id}-{status}.png"
        shot_path = EVID / shot_name
        try:
            drv.save_screenshot(str(shot_path))
            screenshot = str(shot_path)
            try:
                from pytest_html import extras

                if hasattr(report, "extras"):
                    report.extras = getattr(report, "extras", [])
                    report.extras.append(extras.image(str(shot_path)))
            except Exception:
                pass
        except Exception:
            screenshot = ""

    error = ""
    if report.failed and report.longrepr:
        error = str(report.longrepr)[:800]

    step_shots = (
        getattr(drv, "_bdd_step_shots", [])
        if drv is not None
        else (getattr(step_fn, "shots", []) if step_fn else [])
    )
    if cp and screenshot:
        copy_to_cp_folder(screenshot, cp.replace("CP-", "CP-"))

    item.config._selenium_results.append(
        {
            "id": case_id,
            "name": item.name,
            "feature": feature,
            "cp": cp,
            "nodeid": item.nodeid,
            "status": status,
            "duration_ms": duration_ms,
            "steps": list(step_list),
            "step_screenshots": list(step_shots),
            "screenshot": screenshot,
            "error": error,
        }
    )


def _case_id_from_node(item) -> str:
    return case_id_from_node_name(item.name)


def pytest_html_report_title(report):
    report.title = "Suite Gherkin (Cucumber) + Selenium — Cuidarte+ EV5-6"
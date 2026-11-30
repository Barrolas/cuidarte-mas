"""Capturas automáticas por paso y al cierre del escenario (estilo informe Hites)."""
from __future__ import annotations

import re
from pathlib import Path

EVID_ROOT = Path(__file__).resolve().parent.parent / "Evidencias"


def ensure_dirs() -> tuple[Path, Path]:
    selenium = EVID_ROOT / "Selenium"
    steps = selenium / "steps"
    selenium.mkdir(parents=True, exist_ok=True)
    steps.mkdir(parents=True, exist_ok=True)
    return selenium, steps


def case_id_from_node_name(name: str) -> str:
    for pattern in (
        r"AUTH-\d+",
        r"RBAC-\d+",
        r"PAC-\d+",
        r"EXA-\d+",
        r"RES-\d+",
        r"REG-\d+",
    ):
        m = re.search(pattern, name, re.I)
        if m:
            return m.group(0).upper()
    m = re.search(r"(auth|rbac|pac|exa|res|reg)(\d{2})", name, re.I)
    if m:
        return f"{m.group(1).upper()}-{m.group(2)}"
    safe = re.sub(r"[^\w\-]+", "_", name)[:60]
    return safe or "scenario"


def capture_step(driver, case_id: str, step_index: int, label: str) -> str:
    _, steps_dir = ensure_dirs()
    safe_label = re.sub(r"[^\w\-]+", "_", label)[:40]
    fname = f"{case_id}-step{step_index:02d}-{safe_label}.png"
    path = steps_dir / fname
    try:
        driver.save_screenshot(str(path))
        return str(path)
    except Exception:
        return ""


def copy_to_cp_folder(screenshot: str, cp: str) -> None:
    if not screenshot or not cp:
        return
    src = Path(screenshot)
    if not src.is_file():
        return
    dest_dir = EVID_ROOT / cp
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / f"selenium-{src.stem}.png"
    try:
        dest.write_bytes(src.read_bytes())
    except Exception:
        pass
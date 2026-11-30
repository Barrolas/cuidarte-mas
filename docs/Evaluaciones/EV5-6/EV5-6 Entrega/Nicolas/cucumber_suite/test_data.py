"""Datos sintéticos únicos por corrida (CP-09 / CP-10)."""
from __future__ import annotations

import time


def _stamp() -> str:
    return str(int(time.time() * 1000) % 10_000_000)


def _rut_chileno(body: int) -> str:
    s = str(body)
    factors = (2, 3, 4, 5, 6, 7)
    total = sum(int(d) * factors[i % 6] for i, d in enumerate(reversed(s)))
    rem = 11 - (total % 11)
    if rem == 11:
        dv = "0"
    elif rem == 10:
        dv = "K"
    else:
        dv = str(rem)
    if len(s) <= 6:
        dotted = s
    else:
        parts: list[str] = []
        rest = s
        while len(rest) > 3:
            parts.insert(0, rest[-3:])
            rest = rest[:-3]
        if rest:
            parts.insert(0, rest)
        dotted = ".".join(parts)
    return f"{dotted}-{dv}"


def registro_sintetico() -> dict[str, str]:
    s = _stamp()
    pwd = "Selenium#09ok"
    return {
        "usuario": f"paciente.selenium.{s}",
        "correo": f"selenium.reg.{s}@test.local",
        "password": pwd,
        "rut": f"19.{s[:3]}.{s[3:6]}-K" if len(s) >= 6 else f"19.876.543-K",
    }


def paciente_sintetico(marker: str) -> dict[str, str]:
    s = _stamp()
    rut_body = 20_000_000 + (int(s) % 9_000_000)
    return {
        "rut": _rut_chileno(rut_body),
        "primer_nombre": marker,
        "apellido_paterno": "Automatizado",
        "apellido_materno": "EP56",
        "fecha_nacimiento": "1990-05-15",
        "sexo": "M",
        "email": f"paciente.{s}@test.local",
        "telefono": "+56912345678",
    }
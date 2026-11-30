# 00 — Mapa EV5-6 (Nicolás)

Encargo **MITIGAR** incidentes de EP3 y **re-ejecutar** pruebas. No es una segunda ronda de descubrimiento desde cero: partes de EP2/EP3 y cierras lo que te corresponde.

## Flujo en 5 bloques (como el BACKLOG)

```
Bloque 1: Docker + baseline (EV56-00) → JWT env (02) → bcrypt (01)
Bloque 2: logout revoca (03) → /roles (05) → POST auditoría (06)
Bloque 3: auditar descarga (07) → Wireshark (16)
Bloque 4: Selenium Gherkin (11) → SQLMap (12)
Bloque 5: Handoff Ninna + buffer
```

## Tus herramientas

| Herramienta | Tareas EV56 |
|-------------|-------------|
| **Git + Docker** | Todo |
| **Postman** | INC-01…03, 07, 13, 14 retests |
| **pytest-bdd + Selenium** | EV56-11 (`cucumber_suite/`) |
| **SQLMap** | EV56-12 (solo login laboratorio) |
| **Wireshark** | EV56-16 (loopback 3333/4444) |

## Puertos

- Frontend: http://localhost:3333  
- API: http://localhost:4444 · Swagger: http://localhost:4444/docs  
- Postgres (si miras hashes): localhost:15442  

## Checklist rápido antes de mitigar

- [ ] `docker compose up -d --build` OK  
- [ ] Login `medico`/`medico` en UI  
- [ ] Bitácora abierta (`Bitacora_Ejecucion.md`)  
- [ ] Tabla INC con estado inicial (`Tabla_INC_Nicolas.md`)  
- [ ] Carpeta `Evidencias/Baseline/` con 2–3 capturas “antes”

## Relación EP2 → EP5-6

| EP3 (descubierto) | TU mitigación EV56 | Re-test clave |
|-------------------|---------------------|---------------|
| INC-01 texto plano | EV56-01 bcrypt | CP-01 + AUTH-05 |
| INC-02 JWT en repo | EV56-02 env | grep + login |
| INC-03 token post-logout | EV56-03 denylist | CP-07 API + AUTH-03 UI |
| INC-07 `/roles` | EV56-05 middleware | Postman matriz |
| INC-14 POST auditoría | EV56-06 | médico → 401/403 |
| INC-13 descarga sin log | EV56-07 | CP-03 descarga + GET auditoría |

Documentación EP2 de referencia: `docs/Evaluaciones/EV2/EV2 Entrega/Nicolas/` (playbooks CP, bitácora histórica).
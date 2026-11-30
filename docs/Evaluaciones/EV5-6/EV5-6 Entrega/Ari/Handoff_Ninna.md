# Handoff Ari → Ninna (EV5-6 Cuidarte+)

Fecha: 30-nov-2026

## EV56-13 · JMeter (27-nov, 0 % error en todas las fases)

| VU | Samples | Avg | p90 | p95 | Max | Error % | Notas |
|----|---------|-----|-----|-----|-----|---------|-------|
| 1 | — | ~30 ms | — | — | — | 0 % | Línea base |
| 100 | 52 433 | 201 | 246 | 259 | 593 | 0 % | Cumple p95 < 300 ms |
| 500 | 77 576 | 970 | 1279 | 1319 | 2380 | 0 % | Capacidad |
| 1000 | 70 631 | 1929 | 3166 | 3239 | 4671 | 0 % | Capacidad |
| 2500 | 70 528 | 4368 | 6736 | 6772 | 12 929 | 0 % | Capacidad |
| 5000 | 127 371 | 10 831 | 13 706 | 13 735 | 30 862 | 0 % | Límite del host |

Tiempos en ms. Plan: `EV56-13 Cuidarte 5000.jmx`; dashboards fase A–E. No usar `intento1-2500vu`.

## Estado de evidencias (`Ari/Evidencias/`)

- **EV56-04:** delay en rutas eliminado (~5,03 s → ~0,03 s).
- **EV56-08:** CORS restringido y headers (nosniff, DENY, sin x-powered-by).
- **EV56-10 · Lockout:** 5 intentos fallidos → 401; el 6.º → 429. Reintento en ventana de 15 min → 429.
- **EV56-14 · John:** antes (28-nov) «No password hashes loaded»; después (30-nov) 3 hashes bcrypt, cost 1024 → INC-01 verificado.
- **EV56-15 · ZAP baseline after:** HTML + capturas.
- **EV56-17 · Wireshark:** D/E (pcapng).

## Incidentes

- **INC-01** (texto plano): cerrado (bcrypt).
- **INC-04 / INC-05:** cerrados (EV56-04 / EV56-08).
- **INC-06** (errores internos): cerrado (`sendInternalError`).

## Riesgos residuales y limitaciones

- Clave débil en seed de prueba; falta política de contraseñas; mitiga el lockout.
- ZAP autenticado parcial → limitación del informe.
- Detalle de código/merge: ver [`CAMBIOS.md`](./CAMBIOS.md).
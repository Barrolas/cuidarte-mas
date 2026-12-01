# EV56-14 — John retest (INC-01 / CP-15)

**Estado:** before + AFTER **ejecutados**. INC-01 **Verificado** (almacenamiento bcrypt).  
**Ejecutora:** Ari Araya  
**Fechas:** before 2026-11-28 · AFTER 2026-11-30  
**Depende de:** EV56-01 bcrypt (Nicolás) + PR #14 (hash también en alta/edición).

## Archivos

| Archivo | Qué es |
|---------|--------|
| `EV56-14-john-inc01-abierto.png` | Before (28-11): `No password hashes loaded (see FAQ)` — claves aún en texto plano. |
| `AFTER - EV56-14.png` | AFTER (30-11): Loaded 3 password hashes, 3 salts, bcrypt cost 1024. |

`hashes.txt` se montó en el contenedor y **no** quedó versionado (no subir dump plano al remoto).

## Before (2026-11-28)

```text
No password hashes loaded (see FAQ)
```

John solo carga formatos hash (p. ej. bcrypt `$2a$` / `$2b$`). Con contraseñas en claro descarta las líneas → este mensaje. Coincide con EV2 CP-15 / INC-01 en ese corte.

## AFTER (2026-11-30)

John carga **3** hashes bcrypt (costo 10 / 1024 iteraciones) con sales distintas. DoD “hashes bcrypt / no plain” **cumplido** a nivel almacenamiento.

**Conclusión para Ninna:** CP-15 **AFTER OK**. INC-01 **Verificado** (John 30-11 + bcrypt en login/registro/CRUD con PR #14).

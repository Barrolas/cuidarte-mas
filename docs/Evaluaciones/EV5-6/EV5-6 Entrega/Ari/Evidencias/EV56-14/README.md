# EV56-14 — John retest (INC-01 / CP-15)

**Estado:** retest **ejecutado**. INC-01 **sigue abierto** (hashes en texto plano).  
**Ejecutora:** Ari Araya  
**Fecha:** 2026-11-28  
**Depende de:** EV56-01 bcrypt (Nicolás) — aún no aplicado en esta BD.

John **no** reconoció bcrypt. El DoD “hashes bcrypt / no plain” **no** se cumple. Esta carpeta es evidencia de que CP-15 **falla** igual que en EV2.

## Archivos

| Archivo | Qué es |
|---------|--------|
| `EV56-14-john-inc01-abierto.png` | `docker run --rm -v "…/EV56-14:/work" -w /work ghcr.io/openwall/john:latest hashes.txt` → **No password hashes loaded (see FAQ)** |

`hashes.txt` se montó en el contenedor (`-v …/EV56-14:/work`) y **no** quedó versionado (no subir dump plano al remoto).

## Resultado

```text
No password hashes loaded (see FAQ)
```

John solo carga formatos hash (p. ej. bcrypt `$2a$` / `$2b$`). Si el archivo tiene `admin` / `medico` en claro, descarta las líneas → este mensaje. Coincide con EV2 CP-15 / INC-01.

**Conclusión para Ninna:** CP-15 **Falla**. INC-01 no verificado como mitigado. Repetir John cuando Nico deje bcrypt en `usuarios.contrasena`.

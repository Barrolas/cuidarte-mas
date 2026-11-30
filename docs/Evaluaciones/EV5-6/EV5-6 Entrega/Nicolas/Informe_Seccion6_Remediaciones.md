# Borrador §6 — Mitigaciones aplicadas (Nicolás)

> Una frase por INC cerrado. Pegar en **§6 Mejora continua** del informe EP5. Marcar solo los que queden **Verificado** en `Tabla_INC_Nicolas.md`.

| INC | Frase sugerida para informe |
|-----|----------------------------|
| INC-01 | Se implementó almacenamiento de contraseñas con bcrypt (factor de costo ≥10) y validación de longitud mínima, alineado a protección de datos personales (Ley 19.628). |
| INC-02 | El secreto JWT se externalizó a variable de entorno y se eliminó del repositorio, con validación de arranque si falta configuración. |
| INC-03 | El cierre de sesión revoca el token en servidor y limpia credenciales en cliente; el token anterior no autoriza nuevas peticiones API (CP-07). |
| INC-07 | Las operaciones sobre roles exigen autenticación y rol administrador, con respuestas 401/403 para accesos no permitidos. |
| INC-14 | Se restringió la creación arbitraria de registros de auditoría vía POST público, evitando falsificación de trazas. |
| INC-13 | Las descargas de documentos generan evento auditable consultable vía API de auditoría, sin ampliar privilegios del paciente. |

**Residual / mantenimiento (si aplica):**

- Tráfico sin TLS en Docker local documentado; producción debe usar HTTPS (Wireshark EV56-16; sin `tshark` en host → nota en `Evidencias/Wireshark/`).  
- Lockout / rate-limit (EV56-10): implementado en login (5 fallos → 429); evidencia `Evidencias/INC-01/lockout-output.txt`. Coordinar umbral con Ari si JMeter/John lo requiere.

**Estándar citado en narrativa:** ISO/IEC 27001 (controles de autenticación, registro y gestión de secretos).
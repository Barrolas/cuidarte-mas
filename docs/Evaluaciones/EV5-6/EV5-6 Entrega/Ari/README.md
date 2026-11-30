# Ari Araya — EV5-6

**Rol:** rendimiento, DAST (ZAP), John, headers/CORS, fuerza bruta, Wireshark bajo carga.

| Documento | Uso |
|-----------|-----|
| [BACKLOG.md](./BACKLOG.md) | Checklist y DoD de tus ítems |
| [Bitacora_Ejecucion.md](./Bitacora_Ejecucion.md) | Qué corriste, cuándo, resultado |
| [CAMBIOS.md](./CAMBIOS.md) | Registro de cambios de código e incidentes (30-nov) |
| [Handoff_Ninna.md](./Handoff_Ninna.md) | KPIs y estado INC para Ninna |
| [Evidencias/](./Evidencias/README.md) | PNG, TXT, JMeter, ZAP, pcap |

Arranque del ciclo: Docker Compose (`cuidarteplus-frontend-ev` :3333, `cuidarteplus-backend-ev` :4444, `cuidarteplus-postgres-ev` :15442).

**Cerrado (evidencia 25–30 nov):** EV56-04 INC-04 · EV56-08 INC-05 · EV56-10 lockout · EV56-13 JMeter 5000 · EV56-14 John AFTER (bcrypt) · EV56-15 ZAP baseline AFTER (no autenticado) · EV56-17 Wireshark.

**Código post-merge:** rama `fix/merge-pr10` (requireRole async + catch logout con `sendInternalError`). Ver [CAMBIOS.md](./CAMBIOS.md).

**Pendiente operativo:** PR/merge + evidencias · handoff KPIs a Ninna · Sonar (Skarlett) · (limitación) ZAP autenticado.
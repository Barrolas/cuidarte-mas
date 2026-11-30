# 05 — Wireshark sesión (EV56-16)

Objetivo: evidenciar tráfico HTTP en entorno de desarrollo (apoyo **CP-14** / confidencialidad en tránsito).

## Captura

1. Abrir **Wireshark** en Windows.  
2. Interfaz **Npcap Loopback** o adaptador que vea `127.0.0.1`.  
3. Filtro de visualización sugerido después de capturar:

   ```text
   tcp.port == 3333 || tcp.port == 4444
   ```

4. Reproducir:
   - Login en UI (`:3333`)  
   - Una llamada API con **Authorization: Bearer** (Postman o app)  
5. Detener y guardar: `Evidencias/Wireshark/EV56-16-sesion.pcapng`  
6. Exportar 1–2 PNG de paquetes HTTP (sin pegar JWT completo en informe: redactar).

## Qué anotar en bitácora

- ¿TLS en local? (normalmente **no** en compose de lab → tráfico legible en loopback)  
- Implicancia: en producción se exige HTTPS (texto para §6 / 27001)  
- Ruta del pcap y capturas PNG

**DoD:** anexo usable en defensa + nota de redacción de secretos.
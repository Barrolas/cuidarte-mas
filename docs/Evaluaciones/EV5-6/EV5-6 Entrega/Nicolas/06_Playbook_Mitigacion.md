# 06 — Playbook mitigación (paso a paso)

Usa esto junto con [`BACKLOG.md`](./BACKLOG.md). Marca checklist ahí al cerrar cada ítem.

---

## EV56-00 Baseline

1. Branch `feature/nicolas-ev3` · `docker compose up -d --build`  
2. Capturas `Evidencias/Baseline/`  
3. Primera fila en `Bitacora_Ejecucion.md`

---

## EV56-02 INC-02 JWT (antes de rotar en prod mental)

1. `rg JWT_SECRET` / buscar en `BACKEND`  
2. `process.env.JWT_SECRET` obligatorio  
3. `.env.example` + gitignore  
4. Evidencia: captura grep limpio + login Postman → `Evidencias/INC-02/`

---

## EV56-01 INC-01 bcrypt

1. `auth` + seeds: hash cost ≥10  
2. Validar clave ≥12 caracteres en registro/cambio  
3. Postman: login 200, inválido 401, screenshot DB campo no legible  
4. Avisar a Ari (John EV56-14)  
5. `Evidencias/INC-01/` · citar Ley 19.628 art. 11 en bitácora

---

## EV56-03 INC-03 logout

1. Denylist jti/hash en logout; middleware consulta  
2. FE limpia token  
3. `scripts/retest_cp07_api.ps1` → 401 post-logout  
4. Selenium AUTH-03 (UI) en EV56-11  
5. `Evidencias/INC-03/` y `Evidencias/CP-07/`

---

## EV56-05 INC-07 `/roles`

1. JWT + rol admin en mutaciones  
2. Tres pruebas Postman (sin token / médico / admin)  
3. `Evidencias/INC-07/EV56-05-*.png`

---

## EV56-06 INC-14 POST auditoría

1. Cerrar POST público o solo admin/interno  
2. médico POST inventado → 401/403  
3. `Evidencias/INC-14/`

---

## EV56-07 INC-13 descarga auditada

1. Handler descarga → evento `DOCUMENTOS_DESCARGAR` (o nombre acordado)  
2. UI descarga + GET `/auditoria`  
3. `Evidencias/INC-13/`

---

## EV56-11 Selenium Gherkin

Ver [`03_Setup_Selenium_Gherkin.md`](./03_Setup_Selenium_Gherkin.md).

---

## EV56-12 SQLMap

Ver [`04_SQLMap_EV56-12.md`](./04_SQLMap_EV56-12.md).

---

## EV56-16 Wireshark

Ver [`05_Wireshark_EV56-16.md`](./05_Wireshark_EV56-16.md).

---

## EV56-10 lockout (si Ari pide código)

Coordinar umbral con Ari · implementar en auth · retest conjunto · anotar en bitácora bajo “Apoyo”.

---

## Cierre — Handoff

Completar [`Handoff_Ninna.md`](./Handoff_Ninna.md) y enviar a Ninna.
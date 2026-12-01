# Sonar final — `origin/dev` `5f0f614` vs 27-nov `5707693`

**Fecha de esta corrida:** domingo 29-nov-2026, 23:33–23:34 America/Santiago (UTC-3).  
**Motor:** SonarQube Community Build `26.11.0.134175` en `localhost:9000` (misma instancia y proyectos `cuidarteplus-backend` / `cuidarteplus-frontend` de la corrida del 27-nov).  
**Scanner:** `sonarsource/sonar-scanner-cli` 8.5.0, `-Dsonar.sources=src -Dsonar.scm.disabled=true -Dsonar.qualitygate.wait=true`, fuentes de `/tmp/cuidarte-5f0f614` en `5f0f614e92555eb6d09df00493a50213ebe733bd` (merge del PR #12).  
**No se empujó nada a GitHub.**

## PR #12 y INC-01 (breve)

El PR #12 (`c0e271b`, mergeado por Ari el 29-nov a las 23:30 America/Santiago) **no cambia `BACKEND/src`**. Copia `BACKEND/scripts/` al Dockerfile, documenta seeds bcrypt (`admin`/`admin`, `medico`/`medico`, `paciente`/`paciente`) y el uso de `node scripts/hash-lab-seeds.js` para rehashear un volumen Postgres antiguo. Corrige además una nota vieja del `BACKEND/README.md` que decía que las contraseñas iban en texto plano a propósito.

Para INC-01: refuerza el cierre operativo (un stack con volumen sucio puede rehashear seeds sin copiar el script a mano). El PR #14 aplica `bcrypt.hash` también en el alta y la edición de `users.js`; con John AFTER (30-nov) INC-01 queda **Verificado**.

Como el scanner solo analiza `BACKEND/src` y `FRONTEND/src`, las métricas Overall de esta corrida son **idénticas** a las de `ee653c3` (PR #11, 29-nov ~23:24).

## Tabla before / after (Overall Code)

Las cifras comparables con el 27-nov son las de **Overall Code**. El 27-nov el Quality Gate salió Passed con `conditions: []` porque era instancia fresca, sin periodo de New Code. Al reusar esa instancia, el gate “Sonar way” evalúa New Code desde el 27-nov.

| Métrica | BE 27-nov (`5707693`) | BE 29-nov (`5f0f614` = `ee653c3`) | FE 27-nov (`5707693`) | FE 29-nov (`5f0f614` = `ee653c3`) |
|---------|------------------------|-----------------------------------|------------------------|-----------------------------------|
| Quality Gate | Passed (`conditions: []`) | **Failed** (solo New Code: cobertura 0,0 % en 178 líneas nuevas, umbral 80 %; duplicación 8,45 % en 367 líneas nuevas, umbral 3 %). `new_violations = 0`. | Passed | **Passed** (`ignoredConditions: true`; casi no hay código nuevo) |
| Bugs (clásico) | 0 | 0 | 14 | 14 |
| Vulnerabilities | 2 | 2 | 0 | 0 |
| Security rating | E | E | A | A |
| Reliability rating (clásico) | A | A | C | C |
| Reliability (software quality, UI) | C (2 issues) | C (2 issues) | C (17 issues) | C (17 issues) |
| Maintainability | A (2 smells) | A (2 smells) | A (3 smells) | A (3 smells) |
| Security hotspots | 0 | 0 | 0 | 0 |
| Coverage | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| Duplicación | 25,1 % | **18,8 %** | 7,8 % | 7,8 % |
| LoC (`ncloc`) | 2165 | 2237 | 7877 | 7891 |

**Vulnerabilidades del backend (sin cambio de tipo; sí de línea respecto del 27-nov):**

- `src/db.js:6` — BLOCKER `secrets:S6698` (secreto de Postgres en el código).
- `src/routes/documentos.js:28` — MAJOR `javascript:S5693` (límite de `multer` / `fileSize`). El 27-nov apuntaba a `documentos.js:13`.

El Quality Gate en rojo **no** significa que el Overall empeoró: no hay issues nuevos, bajó la duplicación del backend (25,1 % → 18,8 %) y el frontend está igual. El rojo es el umbral de New Code sobre una instancia que el 27-nov todavía no tenía periodo de código nuevo. Un Quality Gate en verde tampoco certifica seguridad: siguen el BLOCKER de `db.js:6` y el MAJOR de multer.

## Rutas de evidencia

Todo en `/workspace/duoc/seguridad/ea3-skarlett/evidencias/sonar-final-5f0f614/`:

| Archivo | Contenido |
|---------|-----------|
| `TABLA_BEFORE_AFTER.md` | Esta nota |
| `2026-11-29_sonar-be-dev-5f0f614.png` | Backend, pestaña Overall Code |
| `2026-11-29_sonar-be-dashboard-5f0f614.png` | Backend, pestaña New Code (las 2 condiciones fallidas) |
| `2026-11-29_sonar-fe-dev-5f0f614.png` | Frontend, Overall Code |
| `2026-11-29_sonar-fe-dashboard-5f0f614.png` | Frontend, New Code |
| `cuidarteplus-backend_qg.json` / `_measures.json` / `_issues.json` | API local (sin tokens) |
| `cuidarteplus-frontend_qg.json` / `_measures.json` / `_issues.json` | API local (sin tokens) |
| `scanner-backend.log` / `scanner-frontend.log` | Salida del scanner (sin tokens) |

# 02 — Retests Postman (INC Nicolás)

**Colección:** `postman/CuidartePlus_Nicolas_EP3.postman_collection.json` (reuso EP3; actualiza requests si cambian rutas).

**Ambiente:** `baseUrl` = `http://localhost:4444`

## Matriz mínima por INC

| INC | EV56 | Requests sugeridos | Esperado post-fix |
|-----|------|--------------------|-------------------|
| INC-01 | 01 | POST `/auth/login` ok / inválido 401 | Clave en BD hasheada; login OK con seed |
| INC-02 | 02 | Login tras rotar `JWT_SECRET` | 200; sin secreto en git |
| INC-03 | 03 | Login → copiar token → POST logout → GET `/examenes` con token viejo | **401** en GET |
| INC-07 | 05 | GET/POST `/roles` sin token / médico / admin | 401 / 403 / 2xx |
| INC-14 | 06 | POST `/auditoria` inventado como médico | **401 o 403** (no 201) |
| INC-13 | 07 | Descargar doc + GET `/auditoria` | Evento descarga registrado |

## CP-07 asistido (script)

Después de implementar logout:

```powershell
cd scripts
.\retest_cp07_api.ps1
```

Guarda salida en `Evidencias/CP-07/retest-api-output.txt` y capturas Postman en la misma carpeta.

## Evidencias

Convención: `Evidencias/INC-XX/descripcion.png` o export JSON Postman.

Registrar cada retest en `Bitacora_Ejecucion.md` y actualizar `Tabla_INC_Nicolas.md`.
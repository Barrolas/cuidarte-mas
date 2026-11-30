# 01 — Setup Docker (EV56-00)

Misma base que EP3. Raíz del repo:

```powershell
cd "E:\CODE\LEARNING\DUOC - INGENIERIA EN INFORMATICA\Seg. y Calidad del Software\cuidarte-mas"
docker compose up -d --build
docker compose ps
```

Comprueba:

- http://localhost:3333/login  
- http://localhost:4444/docs  

Login lab: `medico` / `medico` (también `admin`/`admin`, `paciente`/`paciente`). El dump ya incluye hashes bcrypt.

### Seeds bcrypt y `hash-lab-seeds.js`

El `BACKEND/Dockerfile` copia `scripts/` a la imagen. Si el volumen Postgres quedó con seeds en texto plano (volumen previo a EV56-01), rehashea:

```powershell
docker compose exec cuidarteplus-backend-ev node scripts/hash-lab-seeds.js
```

O reinicia el volumen para cargar el dump hasheado:

```powershell
docker compose down -v
docker compose up -d --build
```

**Baseline (EV56-00):** guarda en `Evidencias/Baseline/`:

1. Login médico OK  
2. (Opcional) Postman: token tras logout aún válido si INC-03 no está cerrado  
3. (Opcional) GET `/roles` sin Bearer si INC-07 abierto  

Anota commit/branch en `Bitacora_Ejecucion.md`.

Guía extendida EP2: [`../../../EV2/EV2 Entrega/Nicolas/01_Setup_Docker.md`](../../../EV2/EV2%20Entrega/Nicolas/01_Setup_Docker.md).
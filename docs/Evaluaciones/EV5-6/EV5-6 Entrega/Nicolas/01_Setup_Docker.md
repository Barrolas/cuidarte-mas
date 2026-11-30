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

**Baseline (EV56-00):** guarda en `Evidencias/Baseline/`:

1. Login médico OK  
2. (Opcional) Postman: token tras logout aún válido si INC-03 no está cerrado  
3. (Opcional) GET `/roles` sin Bearer si INC-07 abierto  

Anota commit/branch en `Bitacora_Ejecucion.md`.

Guía extendida EP2: [`../../../EV2/EV2 Entrega/Nicolas/01_Setup_Docker.md`](../../../EV2/EV2%20Entrega/Nicolas/01_Setup_Docker.md).
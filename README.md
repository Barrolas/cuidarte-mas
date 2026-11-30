# Bienvenido/a

Este proyecto fue desarrollado para la asignatura ISY1102 - Calidad y seguridad en el desarrollo de software. En este repositorio se incluye un Frontend y Backend asociados al Caso B de la asignatura llamado "Sistema de Gestión Cuidarte+".

Cuidarte+ permitirá a médicos registrar pacientes y exámenes médicos, a pacientes visualizar su información clínica y a administradores supervisar, auditar y administrar usuarios y datos del sistema, adicionalmente se debe garantizar el cumplimiento de normativa de protección de datos y estándares de seguridad.

Este proyecto está pensando para ser utilizado de las siguientes maneras:
 - Podrás inicializar el backend y frontend por separado y según tu lo requieras
 - Podrás efectuar análisis de código estático para frontend y backend.
 - Podrás efectuar análisis de código dinámico al levantar ambos servicios.
 - Utilizar docker en lugar de levantar manualmente cada servicio ya que se incluye una imagen para el proyecto completo que inicializa y configura cada elemento del software construido.
 

## Estructura

Abre el proyecto mediante terminal o editor de código de preferencia Visual Studio Code. El software tiene la siguiente estructura de carpetas y archivos
 
```
root
	|/BACKEND
	|/FRONTEND
	|.env
	|.gitignore
	|docker-compose.yml
	|package.json
	|README.md
```
Las variables de entorno no se versionan. Copia el ejemplo y completa los secretos en local:

```bash
cp .env.example .env
```

`JWT_SECRET` y `POSTGRES_PASSWORD` son obligatorios: Docker Compose no trae un valor por defecto y la API no arranca si falta el secreto JWT o la contraseña de la base. No pegues esos valores en el repositorio, en commits ni en la documentación. El archivo `.env.example` lista el resto de variables (puertos de Postgres, API y frontend) para que puedas cambiarlos si ya tienes otros servicios en esos puertos. El backend y el frontend se configuran aparte: copia `BACKEND/.env.example` y `FRONTEND/.env.example` a `.env` en cada carpeta.

## Inicialización con Docker
Abre la terminal y situate en la raíz del proyecto y ejecuta el comando:

1. Ejecuta `docker compose up -d --build` para levantar todos los servicios
2. El frontend estará disponible en `http://localhost:3333` (o el puerto configurado en .env)
3. El backend estará disponible en `http://localhost:4444` (o el puerto configurado en .env)
4. La base de datos estará disponible para conectarse mediante:
	4.1 Host: `localhost`
	4.2 Port: el valor de `PORT_POSTGRES` en `.env` (en el ejemplo, `15442`)
	4.3 Database: el valor de `POSTGRES_DB` en `.env` (en el ejemplo, `cuidarteplus`)
	4.4 Nombre de usuario: el valor de `POSTGRES_USER` en `.env` (en el ejemplo, `postgres`)
	4.5 Contraseña: el valor de `POSTGRES_PASSWORD` en tu `.env` (obligatorio; no hay clave por defecto)

### Credenciales de laboratorio
El dump (`BACKEND/sql/dump-cuidarteplus.sql`) ya trae contraseñas con bcrypt. Login UI/API:

| Usuario | Contraseña |
|---------|------------|
| `admin` | `admin` |
| `medico` | `medico` |
| `paciente` | `paciente` |

Si levantas el stack sobre un volumen Postgres **antiguo** (seeds en texto plano), rehashea desde el contenedor backend (el script va en la imagen):

```bash
docker compose exec cuidarteplus-backend-ev node scripts/hash-lab-seeds.js
```

Desde el host (con `DATABASE_URL` apuntando a Postgres):

```bash
node BACKEND/scripts/hash-lab-seeds.js
```

Volumen limpio (reimporta el dump hasheado):

```bash
docker compose down -v
docker compose up -d --build
```

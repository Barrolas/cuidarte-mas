# Reporte detallado — Suite Selenium Gherkin (EV56-11)

## 1. Identificación

| Campo | Valor |
|-------|-------|
| Proyecto | Cuidarte+ |
| Responsable | Nicolás Barra |
| Evaluación | EV5-6 (MITIGAR) · tarea EV56-11 |
| Tecnología | Gherkin (pytest-bdd) + Selenium 4 + POM |
| Fecha y hora (local) | 30-11-2026 13:15 |
| URL frontend | http://localhost:3333 |

## 2. Resumen ejecutivo

Este reporte resume la ejecución automatizada de escenarios Gherkin sobre la interfaz de Cuidarte+. Cada fila incluye trazabilidad al caso de prueba (CP), descripción del comportamiento esperado, resultado y enlaces a capturas.

| Indicador | Valor | Interpretación |
|-----------|-------|----------------|
| Escenarios ejecutados | 17 | Total de escenarios BDD en la corrida |
| Aprobados | 17 | Cumplieron aserciones UI |
| Fallidos | 0 | Requieren corrección o INC abierto |
| Omitidos | 0 | No ejecutados en esta corrida |
| Tasa de éxito | **100.0%** | KPI para §5 del informe EP5 |
| Duración total | **1.24 min** | Tiempo sumado de escenarios |

### 2.1 Conclusión general de los resultados

Se ejecutaron **17** escenarios sobre la interfaz web. **17** finalizaron **APROBADOS**, **0** fallidos y **0** omitidos, con una tasa de éxito del **100.0%**. La sección 4 resume, en lenguaje natural, lo observado en cada escenario.

## 3. Tabla de resultados por escenario

| ID | Título | CP | Estado ejecución | Resultado esperado (resumen) | Resultado obtenido (resumen) | ms | Captura |
|----|--------|-----|------------------|------------------------------|------------------------------|-----|---------|
| AUTH-01 | Rechazo de credenciales inválidas | CP-01 | APROBADO | URL contiene /login; mensaje visible con texto de credenciales inválid… | La pantalla respondió como se esperaba en este caso de prueba.… | 1103 | `AUTH-01-passed.png` |
| AUTH-02 | Login médico exitoso (humo) | CP-01 | APROBADO | Redirección a /home; etiqueta de rol compatible con «Médico».… | La pantalla respondió como se esperaba en este caso de prueba.… | 2037 | `AUTH-02-passed.png` |
| AUTH-03 | Cierre de sesión desde la UI | CP-07 | APROBADO | Tras logout, URL contiene /login; menú de sesión médico ya no aplica.… | La pantalla respondió como se esperaba en este caso de prueba.… | 4551 | `AUTH-03-passed.png` |
| AUTH-05 | Humo de login por rol (admin, médico, paciente) | CP-01 | APROBADO | Para cada fila del esquema: /home y rol Admin, Médico o Paciente según… | La pantalla respondió como se esperaba en este caso de prueba.… | 2158 | `AUTH-05-passed.png` |
| AUTH-05 | Humo de login por rol (admin, médico, paciente) | CP-01 | APROBADO | Para cada fila del esquema: /home y rol Admin, Médico o Paciente según… | La pantalla respondió como se esperaba en este caso de prueba.… | 1941 | `AUTH-05-passed.png` |
| AUTH-05 | Humo de login por rol (admin, médico, paciente) | CP-01 | APROBADO | Para cada fila del esquema: /home y rol Admin, Médico o Paciente según… | La pantalla respondió como se esperaba en este caso de prueba.… | 1978 | `AUTH-05-passed.png` |
| EXA-01 | Listado de exámenes y apertura de edición | CP-02 / CP-11 | APROBADO | Listado listo; formulario de edición de examen abierto.… | La pantalla respondió como se esperaba en este caso de prueba.… | 4457 | `EXA-01-passed.png` |
| EXA-02 | Editar observaciones y guardar | CP-11 | APROBADO | Toast/listado confirma guardado o texto «Selenium CP-11 auto Gherkin» … | La pantalla respondió como se esperaba en este caso de prueba.… | 6406 | `EXA-02-passed.png` |
| EXA-04 | Eliminar examen con confirmación | CP-11 | APROBADO | Diálogo Confirmar eliminación; examen ya no en listado.… | La pantalla respondió como se esperaba en este caso de prueba.… | 18237 | `EXA-04-passed.png` |
| PAC-01 | Listado de pacientes cargado | CP-10 | APROBADO | Tabla de pacientes visible; ≥1 botón editar.… | La pantalla respondió como se esperaba en este caso de prueba.… | 2705 | `PAC-01-passed.png` |
| PAC-02 | Abrir edición de paciente y volver | CP-10 | APROBADO | Formulario de edición visible; regreso al listado o cancelación OK.… | La pantalla respondió como se esperaba en este caso de prueba.… | 4175 | `PAC-02-passed.png` |
| PAC-03 | Registrar paciente sintético (CP-10 completo) | CP-10 | APROBADO | Toast de éxito; fila con marcador CP10 Selenium visible.… | La pantalla respondió como se esperaba en este caso de prueba.… | 8279 | `PAC-03-passed.png` |
| RBAC-01 | Médico no ve panel admin de usuarios | CP-08 | APROBADO | No aparece «Gestión de Usuarios» + LISTAR USUARIOS como panel admin.… | La pantalla respondió como se esperaba en este caso de prueba.… | 3004 | `RBAC-01-passed.png` |
| RBAC-02 | Admin lista usuarios del seed | CP-08 | APROBADO | Vista con gestión de usuarios y nombres admin, medico y/o paciente en … | La pantalla respondió como se esperaba en este caso de prueba.… | 4131 | `RBAC-02-passed.png` |
| RBAC-03 | Paciente: Mis Resultados sin menú admin | CP-12 | APROBADO | «Mis Resultados» o equivalente visible; sin Auditoría ni Gestión de Us… | La pantalla respondió como se esperaba en este caso de prueba.… | 1834 | `RBAC-03-passed.png` |
| REG-01 | Registro de paciente e inicio de sesión | CP-09 | APROBADO | Cuenta creada; redirección a login o mensaje de éxito; home con rol Pa… | La pantalla respondió como se esperaba en este caso de prueba.… | 4285 | `REG-01-passed.png` |
| RES-01 | Vista Mis Resultados del paciente | CP-12 | APROBADO | Vista de resultados del paciente renderizada (datos o estado vacío vál… | La pantalla respondió como se esperaba en este caso de prueba.… | 3110 | `RES-01-passed.png` |

## 4. Resumen de resultados (lenguaje natural)

Síntesis de lo que se observó en la interfaz en esta corrida. El detalle técnico, pasos y capturas están en la sección 5.

| Escenario | CP | Conclusión |
|-----------|-----|------------|
| AUTH-01 | CP-01 | Con credenciales incorrectas, la app permaneció en login y mostró mensaje de rechazo. (APROBADO) |
| AUTH-02 | CP-01 | El médico ingresó con éxito y accedió al home con su rol visible. (APROBADO) |
| AUTH-03 | CP-07 | Tras cerrar sesión en la interfaz, el usuario volvió a la pantalla de login. No valida revocación JWT (ver REPORTE_CP07_API.md). (APROBADO) |
| AUTH-05 (médico) | CP-01 | El médico inició sesión y llegó al inicio con su rol reconocido. (APROBADO) |
| AUTH-05 (administrador) | CP-01 | El administrador inició sesión y llegó al inicio con su rol reconocido. (APROBADO) |
| AUTH-05 (paciente) | CP-01 | El paciente inició sesión y llegó al inicio con su rol reconocido. (APROBADO) |
| EXA-01 | CP-02 / CP-11 | El médico listó exámenes y abrió el formulario de edición de uno de ellos. (APROBADO) |
| EXA-02 | CP-11 | Modificó las observaciones de un examen y el sistema confirmó el guardado. (APROBADO) |
| EXA-04 | CP-11 | Como admin, creó un examen de prueba y lo eliminó confirmando el diálogo. (APROBADO) |
| PAC-01 | CP-10 | El médico abrió el listado de pacientes y este cargó con registros editables. (APROBADO) |
| PAC-02 | CP-10 | Pudo abrir la ficha de un paciente, editar y regresar al listado sin problemas. (APROBADO) |
| PAC-03 | CP-10 | El médico registró un paciente sintético y apareció en el listado. (APROBADO) |
| RBAC-01 | CP-08 | Como médico, al ir a usuarios no se mostró el panel de administración. (APROBADO) |
| RBAC-02 | CP-08 | Como admin, pudo ver el listado de usuarios del seed en la aplicación. (APROBADO) |
| RBAC-03 | CP-12 | Como paciente, ve sus resultados sin opciones de menú de administración. (APROBADO) |
| REG-01 | CP-09 | Un visitante se registró como paciente e inició sesión correctamente. (APROBADO) |
| RES-01 | CP-12 | El paciente entró a «Mis resultados» y la vista respondió correctamente. (APROBADO) |

## 5. Ficha técnica por escenario

### AUTH-01 — Rechazo de credenciales inválidas

- **Estado:** APROBADO
- **Caso de prueba:** CP-01
- **Feature:** `auth.feature`
- **Precondición:** Aplicación disponible; sin sesión previa.
- **Objetivo / qué valida:** Ingreso de usuario y clave incorrectos. Se espera permanecer en /login y mostrar mensaje de credenciales inválidas (NFR-SEG / RF autenticación).
- **Datos de prueba:** usuario=usuarioinvalido; clave=ClaveIncorrecta#1
- **Resultado esperado:** URL contiene /login; mensaje visible con texto de credenciales inválidas; no se crea sesión válida en el cliente.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Aserciones Gherkin en pantalla de login sin redirección a /home.
- **Duración:** 1103 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. intentar login usuarioinvalido
  3. assert /login
  4. assert mensaje credenciales
- **Evidencia gráfica:** `Evidencias/Selenium/AUTH-01-passed.png`
- **Capturas intermedias:** 4 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### AUTH-02 — Login médico exitoso (humo)

- **Estado:** APROBADO
- **Caso de prueba:** CP-01
- **Feature:** `auth.feature`
- **Precondición:** Usuario médico existente en BD.
- **Objetivo / qué valida:** Credenciales seed médico/medico redirigen a /home y muestran rol Médico.
- **Datos de prueba:** usuario=medico; clave=medico
- **Resultado esperado:** Redirección a /home; etiqueta de rol compatible con «Médico».
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** URL /home y rol visible en layout.
- **Duración:** 2037 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login esperando home medico
  3. assert /home
  4. assert rol Medico
- **Evidencia gráfica:** `Evidencias/Selenium/AUTH-02-passed.png`
- **Capturas intermedias:** 4 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### AUTH-03 — Cierre de sesión desde la UI

- **Estado:** APROBADO
- **Caso de prueba:** CP-07
- **Feature:** `auth.feature`
- **Precondición:** Sesión médico activa.
- **Objetivo / qué valida:** Tras login médico, cerrar sesión desde menú usuario. La UI debe volver a /login (complementar con CP-07 API para INC-03).
- **Datos de prueba:** usuario=medico; clave=medico
- **Resultado esperado:** Tras logout, URL contiene /login; menú de sesión médico ya no aplica.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** assert URL /login tras cerrar sesión en UI.
- **Observación:** No valida revocación JWT (ver REPORTE_CP07_API.md).
- **Duración:** 4551 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login medico
  3. cerrar sesión
  4. assert /login
- **Evidencia gráfica:** `Evidencias/Selenium/AUTH-03-passed.png`
- **Capturas intermedias:** 4 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### AUTH-05 — Humo de login por rol (admin, médico, paciente)

- **Estado:** APROBADO
- **Caso de prueba:** CP-01
- **Feature:** `auth.feature`
- **Precondición:** Usuarios seed sin bloqueo.
- **Objetivo / qué valida:** Valida que cada rol seed accede a /home y muestra etiqueta de rol coherente.
- **Datos de prueba:** medico/medico; admin/admin; paciente/paciente
- **Resultado esperado:** Para cada fila del esquema: /home y rol Admin, Médico o Paciente según usuario.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Tres ejecuciones del esquema BDD (Examples) en verde.
- **Duración:** 2158 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login esperando home medico
  3. assert /home
  4. assert rol Medico
- **Evidencia gráfica:** `Evidencias/Selenium/AUTH-05-passed.png`
- **Capturas intermedias:** 4 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### AUTH-05 — Humo de login por rol (admin, médico, paciente)

- **Estado:** APROBADO
- **Caso de prueba:** CP-01
- **Feature:** `auth.feature`
- **Precondición:** Usuarios seed sin bloqueo.
- **Objetivo / qué valida:** Valida que cada rol seed accede a /home y muestra etiqueta de rol coherente.
- **Datos de prueba:** medico/medico; admin/admin; paciente/paciente
- **Resultado esperado:** Para cada fila del esquema: /home y rol Admin, Médico o Paciente según usuario.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Tres ejecuciones del esquema BDD (Examples) en verde.
- **Duración:** 1941 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login esperando home admin
  3. assert /home
  4. assert rol Admin
- **Evidencia gráfica:** `Evidencias/Selenium/AUTH-05-passed.png`
- **Capturas intermedias:** 4 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### AUTH-05 — Humo de login por rol (admin, médico, paciente)

- **Estado:** APROBADO
- **Caso de prueba:** CP-01
- **Feature:** `auth.feature`
- **Precondición:** Usuarios seed sin bloqueo.
- **Objetivo / qué valida:** Valida que cada rol seed accede a /home y muestra etiqueta de rol coherente.
- **Datos de prueba:** medico/medico; admin/admin; paciente/paciente
- **Resultado esperado:** Para cada fila del esquema: /home y rol Admin, Médico o Paciente según usuario.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Tres ejecuciones del esquema BDD (Examples) en verde.
- **Duración:** 1978 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login esperando home paciente
  3. assert /home
  4. assert rol Paciente
- **Evidencia gráfica:** `Evidencias/Selenium/AUTH-05-passed.png`
- **Capturas intermedias:** 4 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### EXA-01 — Listado de exámenes y apertura de edición

- **Estado:** APROBADO
- **Caso de prueba:** CP-02 / CP-11
- **Feature:** `examenes.feature`
- **Precondición:** Sesión médico.
- **Objetivo / qué valida:** Médico lista exámenes y abre formulario de edición del primero.
- **Datos de prueba:** Sesión medico; /examenes
- **Resultado esperado:** Listado listo; formulario de edición de examen abierto.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** assert_list_ready y assert_edit_form.
- **Duración:** 4457 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login medico
  3. /examenes
  4. assert listado examenes
  5. editar primer examen
  6. assert form examen
- **Evidencia gráfica:** `Evidencias/Selenium/EXA-01-passed.png`
- **Capturas intermedias:** 6 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### EXA-02 — Editar observaciones y guardar

- **Estado:** APROBADO
- **Caso de prueba:** CP-11
- **Feature:** `examenes.feature`
- **Precondición:** Al menos un examen editable.
- **Objetivo / qué valida:** Modifica campo observaciones con marcador de prueba y confirma guardado.
- **Datos de prueba:** Observaciones=Selenium CP-11 auto Gherkin
- **Resultado esperado:** Toast/listado confirma guardado o texto «Selenium CP-11 auto Gherkin» persistido.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Mensaje de éxito o retorno a listado tras guardar.
- **Duración:** 6406 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login medico
  3. /examenes
  4. editar primer examen
  5. observaciones: Selenium CP-11 auto Gherkin
  6. guardar examen
  7. assert guardado examen
- **Evidencia gráfica:** `Evidencias/Selenium/EXA-02-passed.png`
- **Capturas intermedias:** 7 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### EXA-04 — Eliminar examen con confirmación

- **Estado:** APROBADO
- **Caso de prueba:** CP-11
- **Feature:** `examenes_delete.feature`
- **Precondición:** Sesión admin.
- **Objetivo / qué valida:** Admin crea examen marcado, lo elimina desde listado con diálogo MUI.
- **Datos de prueba:** Marcador SELENIUM-EXA-04 en diagnóstico
- **Resultado esperado:** Diálogo Confirmar eliminación; examen ya no en listado.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** EXA-04 en verde; solo admin ve eliminar.
- **Duración:** 18237 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login admin
  3. /examenes
  4. tab nuevo examen
  5. crear examen SELENIUM-EXA-04-5230371
  6. listar examenes
  7. eliminar solicitud SELENIUM-EXA-04-5230371
  8. confirmar eliminación
  9. assert sin SELENIUM-EXA-04-5230371
- **Evidencia gráfica:** `Evidencias/Selenium/EXA-04-passed.png`
- **Capturas intermedias:** 9 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### PAC-01 — Listado de pacientes cargado

- **Estado:** APROBADO
- **Caso de prueba:** CP-10
- **Feature:** `pacientes.feature`
- **Precondición:** Sesión médico; datos seed.
- **Objetivo / qué valida:** Médico abre /pacientes; tabla lista con al menos un registro editable.
- **Datos de prueba:** Sesión medico; ruta /pacientes
- **Resultado esperado:** Tabla de pacientes visible; ≥1 botón editar.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** assert_table_ready y count_edit_buttons ≥ 1.
- **Duración:** 2705 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login medico
  3. /pacientes
  4. assert tabla pacientes
- **Evidencia gráfica:** `Evidencias/Selenium/PAC-01-passed.png`
- **Capturas intermedias:** 4 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### PAC-02 — Abrir edición de paciente y volver

- **Estado:** APROBADO
- **Caso de prueba:** CP-10
- **Feature:** `pacientes.feature`
- **Precondición:** Listado con pacientes.
- **Objetivo / qué valida:** Flujo abrir primer paciente en edición, validar formulario y regresar al listado.
- **Datos de prueba:** Primer registro del listado
- **Resultado esperado:** Formulario de edición visible; regreso al listado o cancelación OK.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Formulario visible y acción volver/cancelar ejecutada.
- **Duración:** 4175 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login medico
  3. /pacientes
  4. editar primer paciente
  5. assert form paciente
  6. volver listado pacientes
- **Evidencia gráfica:** `Evidencias/Selenium/PAC-02-passed.png`
- **Capturas intermedias:** 6 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### PAC-03 — Registrar paciente sintético (CP-10 completo)

- **Estado:** APROBADO
- **Caso de prueba:** CP-10
- **Feature:** `pacientes.feature`
- **Precondición:** Sesión médico.
- **Objetivo / qué valida:** Pestaña Registrar Paciente, formulario mínimo y confirmación en listado.
- **Datos de prueba:** Marcador CP10 Selenium; RUT/email únicos
- **Resultado esperado:** Toast de éxito; fila con marcador CP10 Selenium visible.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** PAC-03 aprobado con datos únicos.
- **Duración:** 8279 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login medico
  3. /pacientes
  4. tab registrar paciente
  5. formulario paciente CP10 Selenium
  6. enviar registro paciente
  7. assert paciente creado
  8. assert listado CP10 Selenium
- **Evidencia gráfica:** `Evidencias/Selenium/PAC-03-passed.png`
- **Capturas intermedias:** 8 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### RBAC-01 — Médico no ve panel admin de usuarios

- **Estado:** APROBADO
- **Caso de prueba:** CP-08
- **Feature:** `rbac.feature`
- **Precondición:** Sesión médico.
- **Objetivo / qué valida:** Navegación a /usuarios como médico no debe mostrar gestión admin LISTAR USUARIOS.
- **Datos de prueba:** Sesión medico; ruta /usuarios
- **Resultado esperado:** No aparece «Gestión de Usuarios» + LISTAR USUARIOS como panel admin.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Contenido de página sin panel de administración de usuarios.
- **Duración:** 3004 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login medico
  3. ir a /usuarios
  4. assert sin panel admin usuarios
- **Evidencia gráfica:** `Evidencias/Selenium/RBAC-01-passed.png`
- **Capturas intermedias:** 4 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### RBAC-02 — Admin lista usuarios del seed

- **Estado:** APROBADO
- **Caso de prueba:** CP-08
- **Feature:** `rbac.feature`
- **Precondición:** Sesión admin.
- **Objetivo / qué valida:** Usuario admin accede a /usuarios y visualiza filas seed (admin, médico, paciente).
- **Datos de prueba:** Sesión admin; ruta /usuarios
- **Resultado esperado:** Vista con gestión de usuarios y nombres admin, medico y/o paciente en tabla.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Texto de página incluye gestión de usuarios y filas seed.
- **Duración:** 4131 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login admin
  3. ir a /usuarios
  4. assert lista usuarios seed
- **Evidencia gráfica:** `Evidencias/Selenium/RBAC-02-passed.png`
- **Capturas intermedias:** 4 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### RBAC-03 — Paciente: Mis Resultados sin menú admin

- **Estado:** APROBADO
- **Caso de prueba:** CP-12
- **Feature:** `rbac.feature`
- **Precondición:** Sesión paciente.
- **Objetivo / qué valida:** Paciente ve resultados; no debe ver Auditoría ni Gestión de Usuarios.
- **Datos de prueba:** Sesión paciente
- **Resultado esperado:** «Mis Resultados» o equivalente visible; sin Auditoría ni Gestión de Usuarios.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Navegación acotada al rol paciente.
- **Duración:** 1834 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login paciente
  3. assert nav paciente
- **Evidencia gráfica:** `Evidencias/Selenium/RBAC-03-passed.png`
- **Capturas intermedias:** 3 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### REG-01 — Registro de paciente e inicio de sesión

- **Estado:** APROBADO
- **Caso de prueba:** CP-09
- **Feature:** `registro.feature`
- **Precondición:** API registro disponible; sin sesión previa.
- **Objetivo / qué valida:** Flujo /registro con datos sintéticos y login posterior como paciente.
- **Datos de prueba:** usuario/correo generados en test_data.registro_sintetico()
- **Resultado esperado:** Cuenta creada; redirección a login o mensaje de éxito; home con rol Paciente.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** REG-01 en verde; usuario único por corrida.
- **Duración:** 4285 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. /registro
  3. registro usuario paciente.selenium.5294360
  4. assert registro OK
  5. login post-registro paciente.selenium.5294360
  6. assert /home
  7. assert rol Paciente
- **Evidencia gráfica:** `Evidencias/Selenium/REG-01-passed.png`
- **Capturas intermedias:** 7 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

### RES-01 — Vista Mis Resultados del paciente

- **Estado:** APROBADO
- **Caso de prueba:** CP-12
- **Feature:** `resultados.feature`
- **Precondición:** Sesión paciente.
- **Objetivo / qué valida:** Paciente accede a /mis-resultados con vista válida o empty state aceptable.
- **Datos de prueba:** Sesión paciente; /mis-resultados
- **Resultado esperado:** Vista de resultados del paciente renderizada (datos o estado vacío válido).
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** assert_patient_results_view sin error.
- **Duración:** 3110 ms
- **Secuencia registrada:**
  1. aplicación disponible (hook @before abre URL base)
  2. login paciente
  3. /mis-resultados
  4. assert mis resultados
- **Evidencia gráfica:** `Evidencias/Selenium/RES-01-passed.png`
- **Capturas intermedias:** 4 imágenes en `Evidencias/Selenium/steps/` (una por paso Gherkin).

## 6. Archivos anexos

| Archivo | Uso |
|---------|-----|
| `EV56-11-report.html` | Reporte pytest-html (autocontenido) |
| `EV56-11-report.json` | Datos estructurados para gráficos / Ninna |
| `INFORME_SELENIUM_AUTO.html` | Vista consolidada para exportar a PDF |
| `Informe_Seccion5_2_Selenium_Gherkin.md` | Texto para pegar en informe DUOC |

## 7. Nota de trazabilidad

Los escenarios UI **no sustituyen** las pruebas API de mitigación (p. ej. CP-07 / INC-03). Consultar además `Evidencias/CP-07/retest-api-output.txt` y `REPORTE_CP07_API.md`.

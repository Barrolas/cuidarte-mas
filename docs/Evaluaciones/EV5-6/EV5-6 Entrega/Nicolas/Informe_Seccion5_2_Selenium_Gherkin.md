# §5.2 — Pruebas automatizadas de interfaz (Selenium + Gherkin)

> **Uso:** copiar al informe `EP5_ISY1102_Estudiante_Formato_Informe.docx` (sección 5.2). Fuente generada automáticamente tras EV56-11.

## 5.2.1 Objetivo

Validar en la capa de presentación que los flujos críticos de **Cuidarte+** (autenticación, control de acceso por rol, pacientes, exámenes y resultados del paciente) se comportan según los casos de prueba del encargo, usando **BDD** (Gherkin + pytest-bdd) y **Selenium 4** con Page Object Model.

## 5.2.2 Alcance y ambiente

| Elemento | Detalle |
|----------|---------|
| Fecha de ejecución | 30-11-2026 13:15 |
| Frontend | http://localhost:3333 |
| API (complemento) | http://localhost:4444 |
| Datos | Usuarios seed de laboratorio (sin datos reales) |
| Herramientas | pytest-bdd, Chrome headless, webdriver-manager |
| Estándares | ISO/IEC 29119, 25010; controles de sesión (27001) |

## 5.2.3 Resumen de resultados

| Métrica | Valor | Comentario |
|---------|-------|------------|
| Escenarios ejecutados | 17 | Incluye esquema AUTH-05 (3 roles) |
| Aprobados | 17 | Aserciones UI satisfechas |
| Fallidos | 0 | Ver detalle y capturas |
| Tasa de éxito | 100.0% | Indicador para dashboard Ninna |
| Duración total | 1.24 minutos | Suma de tiempos por escenario |

## Cobertura de casos de prueba (CP) — alcance Selenium

La suite **EV56-11** automatiza solo flujos con escenario Gherkin y pantallas ya soportadas en `cucumber_suite/`. Los demás CP se retestean con Postman, SQLMap o Wireshark según el backlog.

| CP | Descripción | INC | ¿Selenium? | Escenarios | Otra evidencia | Límite / nota | UI esta corrida |
|----|-------------|-----|------------|------------|----------------|---------------|-----------------|
| CP-01 | Autenticación válida e inválida | INC-01, INC-02 | Sí (parcial) | AUTH-01, AUTH-02, AUTH-05 | Postman + revisión DB/hash | La UI no prueba bcrypt ni JWT en repositorio. | UI aprobada (corrida EV56-11) |
| CP-02 | Médico registra examen | — | Parcial | EXA-01 (listado/edición; no crea examen nuevo) | UI manual o Postman POST /examenes | Falta escenario Gherkin de alta de examen. | UI aprobada (corrida EV56-11) |
| CP-03 | Auditoría de acciones críticas | INC-13, INC-14 | No | — | Postman (upload, auditoría, POST /auditoría) | Evidencia en Evidencias/INC-13, INC-14. | — (sin escenario UI) |
| CP-04 | SQLi en login (laboratorio) | — | No | — | SQLMap (EV56-12) | Prueba de seguridad, no automatización UI. | — (sin escenario UI) |
| CP-07 | Cierre de sesión y revocación JWT | INC-03 | Parcial | AUTH-03 (solo UI /login) | Script Postman `retest_cp07_api.ps1` | Revocación token es API; ver REPORTE_CP07_API.md. Ver retest-api-output.txt. | UI aprobada (corrida EV56-11) |
| CP-08 | Administración de usuarios (RBAC) | INC-07 | Sí | RBAC-01, RBAC-02 | Postman GET /usuarios, /roles | Ruta /roles y mutaciones API fuera de la suite UI. | UI aprobada (corrida EV56-11) |
| CP-09 | Registro rápido paciente | INC-10 (si aplica) | Sí | REG-01 | UI /registro (+ clave débil manual) | Usuario único por corrida; validación de clave débil no automatizada. | UI aprobada (corrida EV56-11) |
| CP-10 | Gestión de pacientes | — | Sí (parcial) | PAC-01, PAC-02, PAC-03 | — | PAC-03 usa formulario mínimo; no borrado de paciente. | UI aprobada (corrida EV56-11) |
| CP-11 | Editar / baja lógica exámenes | — | Parcial | EXA-01, EXA-02, EXA-04 | — | EXA-04 requiere sesión admin; examen sintético. | UI aprobada (corrida EV56-11) |
| CP-12 | Paciente ve solo sus resultados | — | Sí | RBAC-03, RES-01 | Postman IDOR (GET ajenos) | Selenium valida menú/vista; IDOR es API. | UI aprobada (corrida EV56-11) |
| CP-13 | Documentos (formatos, storage) | INC-15, INC-16 | No | — | UI upload + inspección storage | Sin pasos de adjuntar PDF en Gherkin. | — (sin escenario UI) |
| CP-14 | Tráfico / TLS (Wireshark) | — | No | — | Wireshark (EV56-16) | Dueño Skarlett; no es prueba Selenium. | — (sin escenario UI) |

## Incidentes (INC) — Nicolás vs automatización UI

| INC | CP | Descripción | Qué aporta Selenium | Mitigación | Evidencia principal |
|-----|-----|-------------|---------------------|------------|---------------------|
| INC-01 | CP-01 | Contraseñas sin bcrypt | No sustituye retest | EV56-01 | Postman + DB |
| INC-02 | CP-01 | JWT secreto expuesto | No sustituye retest | EV56-02 | grep + login |
| INC-03 | CP-07 | Token válido tras logout | AUTH-03 solo UI | EV56-03 | CP-07 API (parcial en corrida actual) |
| INC-07 | CP-08 | Ruta /roles sin protección | No cubre /roles API | EV56-05 | Postman matriz |
| INC-13 | CP-03 | Descarga sin auditoría | No | EV56-07 | GET /auditoria |
| INC-14 | CP-03 | POST /auditoría abierto | No | EV56-06 | Postman negativo |

## 5.2.4 Matriz de escenarios (trazabilidad)

| ID | Título | CP | Estado | Resultado esperado | Resultado obtenido | ms | Evidencia |
|----|--------|-----|--------|--------------------|--------------------|-----|-----------|
| AUTH-01 | Rechazo de credenciales inválidas | CP-01 | Aprobado | URL contiene /login; mensaje visible con texto de credenciales inválidas; no se  | La pantalla respondió como se esperaba en este caso de prueba.… | 1103 | `Evidencias/Selenium/AUTH-01-passed.png` |
| AUTH-02 | Login médico exitoso (humo) | CP-01 | Aprobado | Redirección a /home; etiqueta de rol compatible con «Médico». | La pantalla respondió como se esperaba en este caso de prueba.… | 2037 | `Evidencias/Selenium/AUTH-02-passed.png` |
| AUTH-03 | Cierre de sesión desde la UI | CP-07 | Aprobado | Tras logout, URL contiene /login; menú de sesión médico ya no aplica. | La pantalla respondió como se esperaba en este caso de prueba.… | 4551 | `Evidencias/Selenium/AUTH-03-passed.png` |
| AUTH-05 | Humo de login por rol (admin, médico, paciente) | CP-01 | Aprobado | Para cada fila del esquema: /home y rol Admin, Médico o Paciente según usuario. | La pantalla respondió como se esperaba en este caso de prueba.… | 2158 | `Evidencias/Selenium/AUTH-05-passed.png` |
| AUTH-05 | Humo de login por rol (admin, médico, paciente) | CP-01 | Aprobado | Para cada fila del esquema: /home y rol Admin, Médico o Paciente según usuario. | La pantalla respondió como se esperaba en este caso de prueba.… | 1941 | `Evidencias/Selenium/AUTH-05-passed.png` |
| AUTH-05 | Humo de login por rol (admin, médico, paciente) | CP-01 | Aprobado | Para cada fila del esquema: /home y rol Admin, Médico o Paciente según usuario. | La pantalla respondió como se esperaba en este caso de prueba.… | 1978 | `Evidencias/Selenium/AUTH-05-passed.png` |
| EXA-01 | Listado de exámenes y apertura de edición | CP-02 / CP-11 | Aprobado | Listado listo; formulario de edición de examen abierto. | La pantalla respondió como se esperaba en este caso de prueba.… | 4457 | `Evidencias/Selenium/EXA-01-passed.png` |
| EXA-02 | Editar observaciones y guardar | CP-11 | Aprobado | Toast/listado confirma guardado o texto «Selenium CP-11 auto Gherkin» persistido | La pantalla respondió como se esperaba en este caso de prueba.… | 6406 | `Evidencias/Selenium/EXA-02-passed.png` |
| EXA-04 | Eliminar examen con confirmación | CP-11 | Aprobado | Diálogo Confirmar eliminación; examen ya no en listado. | La pantalla respondió como se esperaba en este caso de prueba.… | 18237 | `Evidencias/Selenium/EXA-04-passed.png` |
| PAC-01 | Listado de pacientes cargado | CP-10 | Aprobado | Tabla de pacientes visible; ≥1 botón editar. | La pantalla respondió como se esperaba en este caso de prueba.… | 2705 | `Evidencias/Selenium/PAC-01-passed.png` |
| PAC-02 | Abrir edición de paciente y volver | CP-10 | Aprobado | Formulario de edición visible; regreso al listado o cancelación OK. | La pantalla respondió como se esperaba en este caso de prueba.… | 4175 | `Evidencias/Selenium/PAC-02-passed.png` |
| PAC-03 | Registrar paciente sintético (CP-10 completo) | CP-10 | Aprobado | Toast de éxito; fila con marcador CP10 Selenium visible. | La pantalla respondió como se esperaba en este caso de prueba.… | 8279 | `Evidencias/Selenium/PAC-03-passed.png` |
| RBAC-01 | Médico no ve panel admin de usuarios | CP-08 | Aprobado | No aparece «Gestión de Usuarios» + LISTAR USUARIOS como panel admin. | La pantalla respondió como se esperaba en este caso de prueba.… | 3004 | `Evidencias/Selenium/RBAC-01-passed.png` |
| RBAC-02 | Admin lista usuarios del seed | CP-08 | Aprobado | Vista con gestión de usuarios y nombres admin, medico y/o paciente en tabla. | La pantalla respondió como se esperaba en este caso de prueba.… | 4131 | `Evidencias/Selenium/RBAC-02-passed.png` |
| RBAC-03 | Paciente: Mis Resultados sin menú admin | CP-12 | Aprobado | «Mis Resultados» o equivalente visible; sin Auditoría ni Gestión de Usuarios. | La pantalla respondió como se esperaba en este caso de prueba.… | 1834 | `Evidencias/Selenium/RBAC-03-passed.png` |
| REG-01 | Registro de paciente e inicio de sesión | CP-09 | Aprobado | Cuenta creada; redirección a login o mensaje de éxito; home con rol Paciente. | La pantalla respondió como se esperaba en este caso de prueba.… | 4285 | `Evidencias/Selenium/REG-01-passed.png` |
| RES-01 | Vista Mis Resultados del paciente | CP-12 | Aprobado | Vista de resultados del paciente renderizada (datos o estado vacío válido). | La pantalla respondió como se esperaba en este caso de prueba.… | 3110 | `Evidencias/Selenium/RES-01-passed.png` |

## 5.2.5 Resumen de resultados (lenguaje natural)

Tabla sintética para el informe. El detalle técnico queda en evidencias y en la ficha de cada escenario.

| Escenario | CP | Estado | Qué se observó |
|-----------|-----|--------|----------------|
| AUTH-01 | CP-01 | Aprobado | Con credenciales incorrectas, la app permaneció en login y mostró mensaje de rechazo. |
| AUTH-02 | CP-01 | Aprobado | El médico ingresó con éxito y accedió al home con su rol visible. |
| AUTH-03 | CP-07 | Aprobado | Tras cerrar sesión en la interfaz, el usuario volvió a la pantalla de login. No valida revocación JWT (ver REPORTE_CP07_API.md). |
| AUTH-05 (médico) | CP-01 | Aprobado | El médico inició sesión y llegó al inicio con su rol reconocido. |
| AUTH-05 (administrador) | CP-01 | Aprobado | El administrador inició sesión y llegó al inicio con su rol reconocido. |
| AUTH-05 (paciente) | CP-01 | Aprobado | El paciente inició sesión y llegó al inicio con su rol reconocido. |
| EXA-01 | CP-02 / CP-11 | Aprobado | El médico listó exámenes y abrió el formulario de edición de uno de ellos. |
| EXA-02 | CP-11 | Aprobado | Modificó las observaciones de un examen y el sistema confirmó el guardado. |
| EXA-04 | CP-11 | Aprobado | Como admin, creó un examen de prueba y lo eliminó confirmando el diálogo. |
| PAC-01 | CP-10 | Aprobado | El médico abrió el listado de pacientes y este cargó con registros editables. |
| PAC-02 | CP-10 | Aprobado | Pudo abrir la ficha de un paciente, editar y regresar al listado sin problemas. |
| PAC-03 | CP-10 | Aprobado | El médico registró un paciente sintético y apareció en el listado. |
| RBAC-01 | CP-08 | Aprobado | Como médico, al ir a usuarios no se mostró el panel de administración. |
| RBAC-02 | CP-08 | Aprobado | Como admin, pudo ver el listado de usuarios del seed en la aplicación. |
| RBAC-03 | CP-12 | Aprobado | Como paciente, ve sus resultados sin opciones de menú de administración. |
| REG-01 | CP-09 | Aprobado | Un visitante se registró como paciente e inició sesión correctamente. |
| RES-01 | CP-12 | Aprobado | El paciente entró a «Mis resultados» y la vista respondió correctamente. |

## 5.2.6 Ficha técnica por escenario

### AUTH-01 — Rechazo de credenciales inválidas

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-01
- **Qué se validó:** Ingreso de usuario y clave incorrectos. Se espera permanecer en /login y mostrar mensaje de credenciales inválidas (NFR-SEG / RF autenticación).
- **Precondición:** Aplicación disponible; sin sesión previa.
- **Datos de prueba:** usuario=usuarioinvalido; clave=ClaveIncorrecta#1
- **Resultado esperado:** URL contiene /login; mensaje visible con texto de credenciales inválidas; no se crea sesión válida en el cliente.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Aserciones Gherkin en pantalla de login sin redirección a /home.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); intentar login usuarioinvalido; assert /login; assert mensaje credenciales

### AUTH-02 — Login médico exitoso (humo)

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-01
- **Qué se validó:** Credenciales seed médico/medico redirigen a /home y muestran rol Médico.
- **Precondición:** Usuario médico existente en BD.
- **Datos de prueba:** usuario=medico; clave=medico
- **Resultado esperado:** Redirección a /home; etiqueta de rol compatible con «Médico».
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** URL /home y rol visible en layout.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login esperando home medico; assert /home; assert rol Medico

### AUTH-03 — Cierre de sesión desde la UI

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-07
- **Qué se validó:** Tras login médico, cerrar sesión desde menú usuario. La UI debe volver a /login (complementar con CP-07 API para INC-03).
- **Precondición:** Sesión médico activa.
- **Datos de prueba:** usuario=medico; clave=medico
- **Resultado esperado:** Tras logout, URL contiene /login; menú de sesión médico ya no aplica.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** assert URL /login tras cerrar sesión en UI.
- **Observación:** No valida revocación JWT (ver REPORTE_CP07_API.md).
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login medico; cerrar sesión; assert /login

### AUTH-05 — Humo de login por rol (admin, médico, paciente)

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-01
- **Qué se validó:** Valida que cada rol seed accede a /home y muestra etiqueta de rol coherente.
- **Precondición:** Usuarios seed sin bloqueo.
- **Datos de prueba:** medico/medico; admin/admin; paciente/paciente
- **Resultado esperado:** Para cada fila del esquema: /home y rol Admin, Médico o Paciente según usuario.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Tres ejecuciones del esquema BDD (Examples) en verde.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login esperando home medico; assert /home; assert rol Medico

### AUTH-05 — Humo de login por rol (admin, médico, paciente)

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-01
- **Qué se validó:** Valida que cada rol seed accede a /home y muestra etiqueta de rol coherente.
- **Precondición:** Usuarios seed sin bloqueo.
- **Datos de prueba:** medico/medico; admin/admin; paciente/paciente
- **Resultado esperado:** Para cada fila del esquema: /home y rol Admin, Médico o Paciente según usuario.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Tres ejecuciones del esquema BDD (Examples) en verde.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login esperando home admin; assert /home; assert rol Admin

### AUTH-05 — Humo de login por rol (admin, médico, paciente)

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-01
- **Qué se validó:** Valida que cada rol seed accede a /home y muestra etiqueta de rol coherente.
- **Precondición:** Usuarios seed sin bloqueo.
- **Datos de prueba:** medico/medico; admin/admin; paciente/paciente
- **Resultado esperado:** Para cada fila del esquema: /home y rol Admin, Médico o Paciente según usuario.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Tres ejecuciones del esquema BDD (Examples) en verde.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login esperando home paciente; assert /home; assert rol Paciente

### EXA-01 — Listado de exámenes y apertura de edición

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-02 / CP-11
- **Qué se validó:** Médico lista exámenes y abre formulario de edición del primero.
- **Precondición:** Sesión médico.
- **Datos de prueba:** Sesión medico; /examenes
- **Resultado esperado:** Listado listo; formulario de edición de examen abierto.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** assert_list_ready y assert_edit_form.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login medico; /examenes; assert listado examenes; editar primer examen; assert form examen

### EXA-02 — Editar observaciones y guardar

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-11
- **Qué se validó:** Modifica campo observaciones con marcador de prueba y confirma guardado.
- **Precondición:** Al menos un examen editable.
- **Datos de prueba:** Observaciones=Selenium CP-11 auto Gherkin
- **Resultado esperado:** Toast/listado confirma guardado o texto «Selenium CP-11 auto Gherkin» persistido.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Mensaje de éxito o retorno a listado tras guardar.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login medico; /examenes; editar primer examen; observaciones: Selenium CP-11 auto Gherkin; guardar examen; assert guardado examen

### EXA-04 — Eliminar examen con confirmación

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-11
- **Qué se validó:** Admin crea examen marcado, lo elimina desde listado con diálogo MUI.
- **Precondición:** Sesión admin.
- **Datos de prueba:** Marcador SELENIUM-EXA-04 en diagnóstico
- **Resultado esperado:** Diálogo Confirmar eliminación; examen ya no en listado.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** EXA-04 en verde; solo admin ve eliminar.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login admin; /examenes; tab nuevo examen; crear examen SELENIUM-EXA-04-5230371; listar examenes; eliminar solicitud SELENIUM-EXA-04-5230371; confirmar eliminación; assert sin SELENIUM-EXA-04-5230371

### PAC-01 — Listado de pacientes cargado

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-10
- **Qué se validó:** Médico abre /pacientes; tabla lista con al menos un registro editable.
- **Precondición:** Sesión médico; datos seed.
- **Datos de prueba:** Sesión medico; ruta /pacientes
- **Resultado esperado:** Tabla de pacientes visible; ≥1 botón editar.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** assert_table_ready y count_edit_buttons ≥ 1.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login medico; /pacientes; assert tabla pacientes

### PAC-02 — Abrir edición de paciente y volver

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-10
- **Qué se validó:** Flujo abrir primer paciente en edición, validar formulario y regresar al listado.
- **Precondición:** Listado con pacientes.
- **Datos de prueba:** Primer registro del listado
- **Resultado esperado:** Formulario de edición visible; regreso al listado o cancelación OK.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Formulario visible y acción volver/cancelar ejecutada.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login medico; /pacientes; editar primer paciente; assert form paciente; volver listado pacientes

### PAC-03 — Registrar paciente sintético (CP-10 completo)

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-10
- **Qué se validó:** Pestaña Registrar Paciente, formulario mínimo y confirmación en listado.
- **Precondición:** Sesión médico.
- **Datos de prueba:** Marcador CP10 Selenium; RUT/email únicos
- **Resultado esperado:** Toast de éxito; fila con marcador CP10 Selenium visible.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** PAC-03 aprobado con datos únicos.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login medico; /pacientes; tab registrar paciente; formulario paciente CP10 Selenium; enviar registro paciente; assert paciente creado; assert listado CP10 Selenium

### RBAC-01 — Médico no ve panel admin de usuarios

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-08
- **Qué se validó:** Navegación a /usuarios como médico no debe mostrar gestión admin LISTAR USUARIOS.
- **Precondición:** Sesión médico.
- **Datos de prueba:** Sesión medico; ruta /usuarios
- **Resultado esperado:** No aparece «Gestión de Usuarios» + LISTAR USUARIOS como panel admin.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Contenido de página sin panel de administración de usuarios.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login medico; ir a /usuarios; assert sin panel admin usuarios

### RBAC-02 — Admin lista usuarios del seed

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-08
- **Qué se validó:** Usuario admin accede a /usuarios y visualiza filas seed (admin, médico, paciente).
- **Precondición:** Sesión admin.
- **Datos de prueba:** Sesión admin; ruta /usuarios
- **Resultado esperado:** Vista con gestión de usuarios y nombres admin, medico y/o paciente en tabla.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Texto de página incluye gestión de usuarios y filas seed.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login admin; ir a /usuarios; assert lista usuarios seed

### RBAC-03 — Paciente: Mis Resultados sin menú admin

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-12
- **Qué se validó:** Paciente ve resultados; no debe ver Auditoría ni Gestión de Usuarios.
- **Precondición:** Sesión paciente.
- **Datos de prueba:** Sesión paciente
- **Resultado esperado:** «Mis Resultados» o equivalente visible; sin Auditoría ni Gestión de Usuarios.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** Navegación acotada al rol paciente.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login paciente; assert nav paciente

### REG-01 — Registro de paciente e inicio de sesión

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-09
- **Qué se validó:** Flujo /registro con datos sintéticos y login posterior como paciente.
- **Precondición:** API registro disponible; sin sesión previa.
- **Datos de prueba:** usuario/correo generados en test_data.registro_sintetico()
- **Resultado esperado:** Cuenta creada; redirección a login o mensaje de éxito; home con rol Paciente.
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** REG-01 en verde; usuario único por corrida.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); /registro; registro usuario paciente.selenium.5294360; assert registro OK; login post-registro paciente.selenium.5294360; assert /home; assert rol Paciente

### RES-01 — Vista Mis Resultados del paciente

- **Estado de ejecución:** Aprobado
- **CP asociado:** CP-12
- **Qué se validó:** Paciente accede a /mis-resultados con vista válida o empty state aceptable.
- **Precondición:** Sesión paciente.
- **Datos de prueba:** Sesión paciente; /mis-resultados
- **Resultado esperado:** Vista de resultados del paciente renderizada (datos o estado vacío válido).
- **Resultado obtenido:** La pantalla respondió como se esperaba en este caso de prueba.
- **Criterio de aprobación:** assert_patient_results_view sin error.
- **Pasos (log):** aplicación disponible (hook @before abre URL base); login paciente; /mis-resultados; assert mis resultados

## 5.2.7 Complemento API (CP-07 / INC-03)

La revocación de token **no** se infiere solo de la UI. Ver reporte API:
`Evidencias/CP-07/REPORTE_CP07_API.md` y log `retest-api-output.txt`.

## 5.2.8 Conclusión

La corrida EV56-11 obtuvo 17 escenarios aprobados de 17 (100.0% de éxito en UI). Las evidencias gráficas y el reporte consolidado se encuentran en `Evidencias/Selenium/` (`INFORME_SELENIUM_AUTO.html`, `EV56-11-REPORTE_DETALLADO.md`).

## 5.2.9 Anexos recomendados

| Anexo | Ruta |
|-------|------|
| Reporte HTML autocontenido | `Evidencias/Selenium/EV56-11-report.html` |
| Informe visual para PDF | `Evidencias/Selenium/INFORME_SELENIUM_AUTO.html` |
| Reporte narrativo Markdown | `Evidencias/Selenium/EV56-11-REPORTE_DETALLADO.md` |
| Datos JSON (KPI) | `Evidencias/Selenium/EV56-11-report.json` |
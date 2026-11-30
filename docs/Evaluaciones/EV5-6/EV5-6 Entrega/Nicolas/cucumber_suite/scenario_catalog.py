"""Metadatos explícitos por escenario (trazabilidad CP / informe / lectura humana)."""
from __future__ import annotations

SCENARIO_CATALOG: dict[str, dict[str, str]] = {
    "AUTH-01": {
        "resumen_corto": "Con credenciales incorrectas, la app permaneció en login y mostró mensaje de rechazo.",
        "titulo": "Rechazo de credenciales inválidas",
        "descripcion": (
            "Ingreso de usuario y clave incorrectos. Se espera permanecer en /login "
            "y mostrar mensaje de credenciales inválidas (NFR-SEG / RF autenticación)."
        ),
        "resultado_esperado": (
            "URL contiene /login; mensaje visible con texto de credenciales inválidas; "
            "no se crea sesión válida en el cliente."
        ),
        "criterio_aprobacion": "Aserciones Gherkin en pantalla de login sin redirección a /home.",
        "datos_prueba": "usuario=usuarioinvalido; clave=ClaveIncorrecta#1",
        "cp": "CP-01",
        "feature": "auth.feature",
        "criticidad": "Alta",
        "precondicion": "Aplicación disponible; sin sesión previa.",
    },
    "AUTH-02": {
        "resumen_corto": "El médico ingresó con éxito y accedió al home con su rol visible.",
        "titulo": "Login médico exitoso (humo)",
        "descripcion": "Credenciales seed médico/medico redirigen a /home y muestran rol Médico.",
        "resultado_esperado": "Redirección a /home; etiqueta de rol compatible con «Médico».",
        "criterio_aprobacion": "URL /home y rol visible en layout.",
        "datos_prueba": "usuario=medico; clave=medico",
        "cp": "CP-01",
        "feature": "auth.feature",
        "criticidad": "Alta",
        "precondicion": "Usuario médico existente en BD.",
    },
    "AUTH-03": {
        "resumen_corto": "Tras cerrar sesión en la interfaz, el usuario volvió a la pantalla de login.",
        "titulo": "Cierre de sesión desde la UI",
        "descripcion": (
            "Tras login médico, cerrar sesión desde menú usuario. "
            "La UI debe volver a /login (complementar con CP-07 API para INC-03)."
        ),
        "resultado_esperado": "Tras logout, URL contiene /login; menú de sesión médico ya no aplica.",
        "criterio_aprobacion": "assert URL /login tras cerrar sesión en UI.",
        "datos_prueba": "usuario=medico; clave=medico",
        "cp": "CP-07",
        "feature": "auth.feature",
        "criticidad": "Alta",
        "precondicion": "Sesión médico activa.",
        "observacion_inc": "No valida revocación JWT (ver REPORTE_CP07_API.md).",
    },
    "AUTH-05": {
        "resumen_corto": "El usuario de prueba accedió al home y se reconoció el rol correspondiente.",
        "titulo": "Humo de login por rol (admin, médico, paciente)",
        "descripcion": "Valida que cada rol seed accede a /home y muestra etiqueta de rol coherente.",
        "resultado_esperado": "Para cada fila del esquema: /home y rol Admin, Médico o Paciente según usuario.",
        "criterio_aprobacion": "Tres ejecuciones del esquema BDD (Examples) en verde.",
        "datos_prueba": "medico/medico; admin/admin; paciente/paciente",
        "cp": "CP-01",
        "feature": "auth.feature",
        "criticidad": "Media",
        "precondicion": "Usuarios seed sin bloqueo.",
    },
    "RBAC-01": {
        "resumen_corto": "Como médico, al ir a usuarios no se mostró el panel de administración.",
        "titulo": "Médico no ve panel admin de usuarios",
        "descripcion": "Navegación a /usuarios como médico no debe mostrar gestión admin LISTAR USUARIOS.",
        "resultado_esperado": "No aparece «Gestión de Usuarios» + LISTAR USUARIOS como panel admin.",
        "criterio_aprobacion": "Contenido de página sin panel de administración de usuarios.",
        "datos_prueba": "Sesión medico; ruta /usuarios",
        "cp": "CP-08",
        "feature": "rbac.feature",
        "criticidad": "Alta",
        "precondicion": "Sesión médico.",
    },
    "RBAC-02": {
        "resumen_corto": "Como admin, pudo ver el listado de usuarios del seed en la aplicación.",
        "titulo": "Admin lista usuarios del seed",
        "descripcion": "Usuario admin accede a /usuarios y visualiza filas seed (admin, médico, paciente).",
        "resultado_esperado": "Vista con gestión de usuarios y nombres admin, medico y/o paciente en tabla.",
        "criterio_aprobacion": "Texto de página incluye gestión de usuarios y filas seed.",
        "datos_prueba": "Sesión admin; ruta /usuarios",
        "cp": "CP-08",
        "feature": "rbac.feature",
        "criticidad": "Alta",
        "precondicion": "Sesión admin.",
    },
    "RBAC-03": {
        "resumen_corto": "Como paciente, ve sus resultados sin opciones de menú de administración.",
        "titulo": "Paciente: Mis Resultados sin menú admin",
        "descripcion": "Paciente ve resultados; no debe ver Auditoría ni Gestión de Usuarios.",
        "resultado_esperado": "«Mis Resultados» o equivalente visible; sin Auditoría ni Gestión de Usuarios.",
        "criterio_aprobacion": "Navegación acotada al rol paciente.",
        "datos_prueba": "Sesión paciente",
        "cp": "CP-12",
        "feature": "rbac.feature",
        "criticidad": "Media",
        "precondicion": "Sesión paciente.",
    },
    "PAC-01": {
        "resumen_corto": "El médico abrió el listado de pacientes y este cargó con registros editables.",
        "titulo": "Listado de pacientes cargado",
        "descripcion": "Médico abre /pacientes; tabla lista con al menos un registro editable.",
        "resultado_esperado": "Tabla de pacientes visible; ≥1 botón editar.",
        "criterio_aprobacion": "assert_table_ready y count_edit_buttons ≥ 1.",
        "datos_prueba": "Sesión medico; ruta /pacientes",
        "cp": "CP-10",
        "feature": "pacientes.feature",
        "criticidad": "Media",
        "precondicion": "Sesión médico; datos seed.",
    },
    "REG-01": {
        "resumen_corto": "Un visitante se registró como paciente e inició sesión correctamente.",
        "titulo": "Registro de paciente e inicio de sesión",
        "descripcion": "Flujo /registro con datos sintéticos y login posterior como paciente.",
        "resultado_esperado": "Cuenta creada; redirección a login o mensaje de éxito; home con rol Paciente.",
        "criterio_aprobacion": "REG-01 en verde; usuario único por corrida.",
        "datos_prueba": "usuario/correo generados en test_data.registro_sintetico()",
        "cp": "CP-09",
        "feature": "registro.feature",
        "criticidad": "Media",
        "precondicion": "API registro disponible; sin sesión previa.",
    },
    "PAC-02": {
        "resumen_corto": "Pudo abrir la ficha de un paciente, editar y regresar al listado sin problemas.",
        "titulo": "Abrir edición de paciente y volver",
        "descripcion": "Flujo abrir primer paciente en edición, validar formulario y regresar al listado.",
        "resultado_esperado": "Formulario de edición visible; regreso al listado o cancelación OK.",
        "criterio_aprobacion": "Formulario visible y acción volver/cancelar ejecutada.",
        "datos_prueba": "Primer registro del listado",
        "cp": "CP-10",
        "feature": "pacientes.feature",
        "criticidad": "Media",
        "precondicion": "Listado con pacientes.",
    },
    "PAC-03": {
        "resumen_corto": "El médico registró un paciente sintético y apareció en el listado.",
        "titulo": "Registrar paciente sintético (CP-10 completo)",
        "descripcion": "Pestaña Registrar Paciente, formulario mínimo y confirmación en listado.",
        "resultado_esperado": "Toast de éxito; fila con marcador CP10 Selenium visible.",
        "criterio_aprobacion": "PAC-03 aprobado con datos únicos.",
        "datos_prueba": "Marcador CP10 Selenium; RUT/email únicos",
        "cp": "CP-10",
        "feature": "pacientes.feature",
        "criticidad": "Media",
        "precondicion": "Sesión médico.",
    },
    "EXA-01": {
        "resumen_corto": "El médico listó exámenes y abrió el formulario de edición de uno de ellos.",
        "titulo": "Listado de exámenes y apertura de edición",
        "descripcion": "Médico lista exámenes y abre formulario de edición del primero.",
        "resultado_esperado": "Listado listo; formulario de edición de examen abierto.",
        "criterio_aprobacion": "assert_list_ready y assert_edit_form.",
        "datos_prueba": "Sesión medico; /examenes",
        "cp": "CP-02 / CP-11",
        "feature": "examenes.feature",
        "criticidad": "Media",
        "precondicion": "Sesión médico.",
    },
    "EXA-04": {
        "resumen_corto": "Como admin, creó un examen de prueba y lo eliminó confirmando el diálogo.",
        "titulo": "Eliminar examen con confirmación",
        "descripcion": "Admin crea examen marcado, lo elimina desde listado con diálogo MUI.",
        "resultado_esperado": "Diálogo Confirmar eliminación; examen ya no en listado.",
        "criterio_aprobacion": "EXA-04 en verde; solo admin ve eliminar.",
        "datos_prueba": "Marcador SELENIUM-EXA-04 en diagnóstico",
        "cp": "CP-11",
        "feature": "examenes_delete.feature",
        "criticidad": "Media",
        "precondicion": "Sesión admin.",
    },
    "EXA-02": {
        "resumen_corto": "Modificó las observaciones de un examen y el sistema confirmó el guardado.",
        "titulo": "Editar observaciones y guardar",
        "descripcion": "Modifica campo observaciones con marcador de prueba y confirma guardado.",
        "resultado_esperado": "Toast/listado confirma guardado o texto «Selenium CP-11 auto Gherkin» persistido.",
        "criterio_aprobacion": "Mensaje de éxito o retorno a listado tras guardar.",
        "datos_prueba": "Observaciones=Selenium CP-11 auto Gherkin",
        "cp": "CP-11",
        "feature": "examenes.feature",
        "criticidad": "Media",
        "precondicion": "Al menos un examen editable.",
    },
    "RES-01": {
        "resumen_corto": "El paciente entró a «Mis resultados» y la vista respondió correctamente.",
        "titulo": "Vista Mis Resultados del paciente",
        "descripcion": "Paciente accede a /mis-resultados con vista válida o empty state aceptable.",
        "resultado_esperado": "Vista de resultados del paciente renderizada (datos o estado vacío válido).",
        "criterio_aprobacion": "assert_patient_results_view sin error.",
        "datos_prueba": "Sesión paciente; /mis-resultados",
        "cp": "CP-12",
        "feature": "resultados.feature",
        "criticidad": "Media",
        "precondicion": "Sesión paciente.",
    },
}


def _resultado_obtenido(status: str, steps: list[str], error: str) -> str:
    if status == "passed":
        return "La pantalla respondió como se esperaba en este caso de prueba."
    if status == "skipped":
        return "Escenario omitido en esta corrida (no se evaluó el criterio)."
    return f"No se cumplieron las aserciones. Detalle: {error[:600] if error else 'sin stack en reporte.'}"


def _rol_desde_registro(r: dict) -> str:
    blob = " ".join(
        (
            str(r.get("name", "")),
            str(r.get("nodeid", "")),
            " ".join(r.get("steps", [])),
        )
    ).lower()
    for rol, etiqueta in (("admin", "administrador"), ("medico", "médico"), ("paciente", "paciente")):
        if rol in blob:
            return etiqueta
    return ""


def _etiqueta_ejecucion(r: dict) -> str:
    """Distingue variantes del esquema (p. ej. AUTH-05 por rol)."""
    sid = r.get("id", "")
    if sid == "AUTH-05":
        rol = _rol_desde_registro(r)
        if rol:
            return f"{sid} ({rol})"
    return sid


def resumen_resultado_natural(r: dict, *, incluir_veredicto: bool = False) -> str:
    """Una o dos frases en lenguaje natural para el consolidado de resultados."""
    estado = r.get("status", "")
    cp = r.get("cp", "")
    sid = r.get("id", "")
    base = SCENARIO_CATALOG.get(sid, {})
    texto = base.get("resumen_corto", r.get("titulo", sid))

    if sid == "AUTH-05":
        rol = _rol_desde_registro(r)
        if rol == "médico":
            texto = "El médico inició sesión y llegó al inicio con su rol reconocido."
        elif rol == "administrador":
            texto = "El administrador inició sesión y llegó al inicio con su rol reconocido."
        elif rol == "paciente":
            texto = "El paciente inició sesión y llegó al inicio con su rol reconocido."

    if estado == "failed":
        texto = "No se logró el comportamiento esperado en pantalla."

    frase = texto
    if incluir_veredicto:
        veredicto = {"passed": "Aprobado", "failed": "Rechazado", "skipped": "No ejecutado"}.get(estado, estado)
        if estado == "passed":
            frase = f"{texto} Se considera **{veredicto}** para {cp}."
        elif estado == "failed":
            frase = f"{texto} **{veredicto}** para {cp}."
        else:
            frase = f"Prueba **{veredicto}** ({cp})."

    if r.get("observacion") and estado == "passed":
        frase += f" {r['observacion'].rstrip('.')}."
    return frase


def descripcion_resultado_narrativa(r: dict) -> str:
    """Resumen breve usado en informes (sin tecnicismos de automatización)."""
    return resumen_resultado_natural(r)


def enrich_test(case_id: str, status: str = "passed", steps: list[str] | None = None, error: str = "") -> dict[str, str]:
    base = SCENARIO_CATALOG.get(case_id, {})
    steps = steps or []
    return {
        "titulo": base.get("titulo", case_id),
        "descripcion": base.get("descripcion", "—"),
        "resultado_esperado": base.get("resultado_esperado", "—"),
        "resultado_obtenido": _resultado_obtenido(status, steps, error),
        "criterio_aprobacion": base.get("criterio_aprobacion", "—"),
        "datos_prueba": base.get("datos_prueba", "—"),
        "observacion": base.get("observacion_inc", ""),
        "cp": base.get("cp", ""),
        "feature_file": base.get("feature", ""),
        "criticidad": base.get("criticidad", ""),
        "precondicion": base.get("precondicion", ""),
    }
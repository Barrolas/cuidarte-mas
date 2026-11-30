"""
Definiciones de pasos (glue Cucumber).

Regla: los pasos orquestan el lenguaje de negocio; la interacción con el DOM vive en pages/ (POM).
"""
from __future__ import annotations

from pytest_bdd import given, parsers, then, when

from test_data import paciente_sintetico, registro_sintetico


@given("que la aplicación está disponible en la URL base")
def app_disponible(bdd_step_log):
    bdd_step_log("aplicación disponible (hook @before abre URL base)")


@given(parsers.parse('que inicié sesión como "{usuario}" con clave "{clave}"'))
def sesion_iniciada(world, usuario, clave, bdd_step_log):
    bdd_step_log(f"login {usuario}")
    world.login.login_expect_home(usuario, clave)


@when(parsers.parse('inicio sesión con usuario "{usuario}" y clave "{clave}"'))
def login_sin_home(world, usuario, clave, bdd_step_log):
    bdd_step_log(f"intentar login {usuario}")
    world.login.login(usuario, clave)


@when(parsers.parse('inicio sesión con usuario "{usuario}" y clave "{clave}" esperando home'))
def login_con_home(world, usuario, clave, bdd_step_log):
    bdd_step_log(f"login esperando home {usuario}")
    world.login.login_expect_home(usuario, clave)


@when("cierro sesión desde el menú de usuario")
def logout_ui(world, bdd_step_log):
    bdd_step_log("cerrar sesión")
    world.layout.sleep(1.2)
    world.layout.logout()


@when(parsers.parse('navego a la ruta "{ruta}"'))
def navegar_ruta(world, ruta, bdd_step_log):
    bdd_step_log(f"ir a {ruta}")
    world.layout.open(ruta)
    world.layout.sleep(1.0)


@when("abro el listado de pacientes")
def abrir_pacientes(world, bdd_step_log):
    bdd_step_log("/pacientes")
    world.pacientes.open_list()


@when("abro la edición del primer paciente")
def editar_primer_paciente(world, bdd_step_log):
    bdd_step_log("editar primer paciente")
    world.pacientes.open_first_edit()


@when("abro el listado de exámenes")
def abrir_examenes(world, bdd_step_log):
    bdd_step_log("/examenes")
    world.examenes.open_list()


@when("abro la edición del primer examen")
def editar_primer_examen(world, bdd_step_log):
    bdd_step_log("editar primer examen")
    world.examenes.open_first_edit()


@when(parsers.parse('escribo observaciones "{texto}"'))
def escribir_observaciones(world, texto, bdd_step_log):
    bdd_step_log(f"observaciones: {texto}")
    world.examenes.set_observaciones(texto)


@when("guardo el examen")
def guardar_examen(world, bdd_step_log):
    bdd_step_log("guardar examen")
    world.examenes.save_examen()


@when("abro la pantalla de registro")
def abrir_registro(world, bdd_step_log):
    bdd_step_log("/registro")
    world.register.open_register()


@when("completo el registro con datos sintéticos de prueba")
def registro_sintetico_step(world, bdd_step_log):
    data = registro_sintetico()
    world.scratch["registro"] = data
    bdd_step_log(f"registro usuario {data['usuario']}")
    world.register.fill_and_submit(
        data["usuario"],
        data["correo"],
        data["password"],
        data.get("rut", ""),
    )


@when("inicio sesión con el usuario recién registrado")
def login_registrado(world, bdd_step_log):
    data = world.scratch.get("registro", {})
    assert data.get("usuario"), "Falta usuario de registro en contexto"
    bdd_step_log(f"login post-registro {data['usuario']}")
    world.login.login_expect_home(data["usuario"], data["password"])


@when("abro la pestaña registrar paciente")
def tab_registrar_paciente(world, bdd_step_log):
    bdd_step_log("tab registrar paciente")
    world.pacientes.open_tab_registrar()


@when(parsers.parse('completo el formulario mínimo de paciente con marcador "{marker}"'))
def fill_paciente_min(world, marker, bdd_step_log):
    data = paciente_sintetico(marker)
    world.scratch["paciente"] = data
    bdd_step_log(f"formulario paciente {marker}")
    world.pacientes.fill_minimal_create_form(data)


@when("envío el registro del paciente")
def submit_paciente(world, bdd_step_log):
    bdd_step_log("enviar registro paciente")
    world.pacientes.submit_create_patient()


@when("abro la pestaña nuevo examen")
def tab_nuevo_examen(world, bdd_step_log):
    bdd_step_log("tab nuevo examen")
    world.examenes.open_tab_nuevo()


@when(parsers.parse('creo un examen de prueba con marcador "{marker}"'))
def crear_examen_marker(world, marker, bdd_step_log):
    from test_data import _stamp

    marker = f"{marker}-{_stamp()}"
    world.scratch["examen_marker"] = marker
    bdd_step_log(f"crear examen {marker}")
    world.examenes.create_examen_with_marker(marker)


@when("vuelvo al listado de exámenes")
def volver_listado_examenes(world, bdd_step_log):
    bdd_step_log("listar examenes")
    world.examenes.open_tab_listar()


@when(parsers.parse('solicito eliminar el examen con marcador "{marker}"'))
def solicitar_borrar_examen(world, marker, bdd_step_log):
    marker = world.scratch.get("examen_marker", marker)
    bdd_step_log(f"eliminar solicitud {marker}")
    world.examenes.request_delete_examen_with_marker(marker)


@when("confirmo la eliminación en el diálogo")
def confirmar_borrar_examen(world, bdd_step_log):
    bdd_step_log("confirmar eliminación")
    world.examenes.confirm_delete_dialog()


@when("abro la vista de mis resultados")
def abrir_mis_resultados(world, bdd_step_log):
    bdd_step_log("/mis-resultados")
    world.resultados.open()


@then("permanezco en la página de login")
def assert_en_login(world, bdd_step_log):
    bdd_step_log("assert /login")
    assert "/login" in world.login.driver.current_url


@then("veo un mensaje de credenciales inválidas")
def assert_credenciales_invalidas(world, bdd_step_log):
    bdd_step_log("assert mensaje credenciales")
    text = world.login.wait_invalid_credentials_message()
    assert "Credenciales" in text or "inválid" in text.lower()


@then("estoy en el home de la aplicación")
def assert_home(world, bdd_step_log):
    bdd_step_log("assert /home")
    assert "/home" in world.login.driver.current_url


@then(parsers.parse('el rol visible es compatible con "{rol}"'))
def assert_rol(world, rol, bdd_step_log):
    bdd_step_log(f"assert rol {rol}")
    assert world.layout.role_label_visible(rol) or world.layout.role_label_visible(rol.lower())


@then("no veo el panel de gestión de usuarios administrador")
def assert_sin_panel_admin(world, bdd_step_log):
    bdd_step_log("assert sin panel admin usuarios")
    text = world.layout.body_text()
    tiene_panel = "Gestión de Usuarios" in text and "LISTAR USUARIOS" in text.upper()
    assert not tiene_panel


@then("veo la gestión de usuarios con filas del seed")
def assert_panel_usuarios(world, bdd_step_log):
    bdd_step_log("assert lista usuarios seed")
    world.layout.sleep(0.8)
    text = world.layout.body_text()
    assert "Gestión de Usuarios" in text or "USUARIOS" in text.upper()
    assert "admin" in text.lower()
    assert "medico" in text.lower() or "paciente" in text.lower()


@then("la navegación del paciente muestra resultados sin auditoría ni usuarios")
def assert_nav_paciente(world, bdd_step_log):
    bdd_step_log("assert nav paciente")
    text = world.layout.body_text()
    assert "Mis Resultados" in text or "Resultados" in text
    assert "Auditoría" not in text and "Auditoria" not in text
    assert "Gestión de Usuarios" not in text


@then("la tabla de pacientes está lista con al menos un registro")
def assert_tabla_pacientes(world, bdd_step_log):
    bdd_step_log("assert tabla pacientes")
    world.pacientes.assert_table_ready()
    assert world.pacientes.count_edit_buttons() >= 1


@then("veo el formulario de edición de paciente")
def assert_form_paciente(world, bdd_step_log):
    bdd_step_log("assert form paciente")
    world.pacientes.assert_edit_form_visible()


@then("regreso al listado si es posible")
def volver_listado_pacientes(world, bdd_step_log):
    bdd_step_log("volver listado pacientes")
    world.pacientes.cancel_or_back_if_possible()


@then("el listado de exámenes está listo")
def assert_lista_examenes(world, bdd_step_log):
    bdd_step_log("assert listado examenes")
    world.examenes.assert_list_ready()


@then("veo el formulario de edición de examen")
def assert_form_examen(world, bdd_step_log):
    bdd_step_log("assert form examen")
    world.examenes.assert_edit_form()


@then("el guardado se confirma por mensaje o vuelta al listado")
def assert_guardado_examen(world, bdd_step_log):
    bdd_step_log("assert guardado examen")
    text = world.examenes.wait_success_toast_or_list()
    marker = "Selenium CP-11 auto Gherkin"
    assert (
        "exitosamente" in text.lower()
        or "actualizado" in text.lower()
        or "LISTAR" in text.upper()
        or marker in text
    ), text[:500]


@then("veo la vista de resultados del paciente o un estado vacío válido")
def assert_vista_resultados(world, bdd_step_log):
    bdd_step_log("assert mis resultados")
    world.resultados.assert_patient_results_view()


@then("veo confirmación de cuenta creada")
def assert_registro_ok(world, bdd_step_log):
    bdd_step_log("assert registro OK")
    text = world.register.wait_success_or_login_redirect()
    assert (
        "cuenta creada" in text.lower()
        or "exitosamente" in text.lower()
        or "/login" in world.register.driver.current_url
    ), text[:400]


@then("el registro de paciente se confirma")
def assert_paciente_creado(world, bdd_step_log):
    bdd_step_log("assert paciente creado")
    text = world.pacientes.wait_create_success()
    assert "exitosamente" in text.lower() or "listar pacientes" in text.lower()


@then(parsers.parse('el listado contiene el paciente "{marker}"'))
def assert_paciente_en_lista(world, marker, bdd_step_log):
    bdd_step_log(f"assert listado {marker}")
    world.pacientes.open_tab_listar()
    world.pacientes.assert_table_contains(marker)


@then(parsers.parse('el examen con marcador ya no aparece en el listado'))
def assert_examen_borrado(world, bdd_step_log):
    marker = world.scratch.get("examen_marker", "SELENIUM-EXA-04")
    bdd_step_log(f"assert sin {marker}")
    world.examenes.open_tab_listar()
    world.examenes.assert_marker_absent(marker)
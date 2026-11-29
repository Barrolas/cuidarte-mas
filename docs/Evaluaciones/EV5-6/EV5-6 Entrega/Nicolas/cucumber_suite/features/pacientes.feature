# language: es
@PAC
Característica: Gestión de pacientes
  Como médico
  Quiero listar y editar pacientes
  Para mantener la información clínica

  Antecedentes:
    Dado que la aplicación está disponible en la URL base
    Y que inicié sesión como "medico" con clave "medico"

  @CP-10
  Escenario: PAC-01 Listado de pacientes cargado
    Cuando abro el listado de pacientes
    Entonces la tabla de pacientes está lista con al menos un registro

  @CP-10
  Escenario: PAC-02 Abrir formulario de edición y volver
    Cuando abro el listado de pacientes
    Y abro la edición del primer paciente
    Entonces veo el formulario de edición de paciente
    Y regreso al listado si es posible

  @CP-10
  Escenario: PAC-03 Registrar paciente sintético en la UI
    Cuando abro el listado de pacientes
    Y abro la pestaña registrar paciente
    Y completo el formulario mínimo de paciente con marcador "CP10 Selenium"
    Y envío el registro del paciente
    Entonces el registro de paciente se confirma
    Y el listado contiene el paciente "CP10 Selenium"
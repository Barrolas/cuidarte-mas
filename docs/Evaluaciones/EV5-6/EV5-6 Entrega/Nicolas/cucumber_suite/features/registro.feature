# language: es
@REG
Característica: Registro de paciente (CP-09)
  Como visitante
  Quiero registrarme en la aplicación
  Para acceder como paciente

  Antecedentes:
    Dado que la aplicación está disponible en la URL base

  @CP-09
  Escenario: REG-01 Registro exitoso e inicio de sesión
    Cuando abro la pantalla de registro
    Y completo el registro con datos sintéticos de prueba
    Entonces veo confirmación de cuenta creada
    Cuando inicio sesión con el usuario recién registrado
    Entonces estoy en el home de la aplicación
    Y el rol visible es compatible con "Paciente"
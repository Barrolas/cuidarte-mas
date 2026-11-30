# language: es
@AUTH
Característica: Autenticación y sesión
  Como usuario de Cuidarte+
  Quiero autenticarme y cerrar sesión
  Para acceder según mi rol de forma controlada

  Antecedentes:
    Dado que la aplicación está disponible en la URL base

  @CP-01
  Escenario: AUTH-01 Login con credenciales inválidas
    Cuando inicio sesión con usuario "usuarioinvalido" y clave "ClaveIncorrecta#1"
    Entonces permanezco en la página de login
    Y veo un mensaje de credenciales inválidas

  @CP-01 @smoke
  Escenario: AUTH-02 Login médico exitoso
    Cuando inicio sesión con usuario "medico" y clave "medico" esperando home
    Entonces estoy en el home de la aplicación
    Y el rol visible es compatible con "Medico"

  @CP-07
  Escenario: AUTH-03 Logout desde la UI redirige a login
    Dado que inicié sesión como "medico" con clave "medico"
    Cuando cierro sesión desde el menú de usuario
    Entonces permanezco en la página de login

  @smoke
  Esquema del escenario: AUTH-05 Humo de login por rol post-mitigación
    Cuando inicio sesión con usuario "<usuario>" y clave "<clave>" esperando home
    Entonces estoy en el home de la aplicación
    Y el rol visible es compatible con "<rol_esperado>"

    Ejemplos:
      | usuario  | clave    | rol_esperado |
      | medico   | medico   | Medico       |
      | admin    | admin    | Admin        |
      | paciente | paciente | Paciente     |
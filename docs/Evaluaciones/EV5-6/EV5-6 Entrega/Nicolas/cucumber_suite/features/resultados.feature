# language: es
@RES
Característica: Mis resultados (paciente)
  Como paciente
  Quiero ver mis resultados de exámenes
  Para consultar mi información de salud

  Antecedentes:
    Dado que la aplicación está disponible en la URL base
    Y que inicié sesión como "paciente" con clave "paciente"

  @CP-12
  Escenario: RES-01 Vista Mis Resultados
    Cuando abro la vista de mis resultados
    Entonces veo la vista de resultados del paciente o un estado vacío válido
# language: es
@EXA
Característica: Eliminación de exámenes con confirmación (CP-11)
  Como administrador
  Quiero eliminar un examen de prueba con confirmación
  Para validar baja lógica en UI

  Antecedentes:
    Dado que la aplicación está disponible en la URL base
    Y que inicié sesión como "admin" con clave "admin"

  @CP-11
  Escenario: EXA-04 Eliminar examen con diálogo de confirmación
    Cuando abro el listado de exámenes
    Y abro la pestaña nuevo examen
    Y creo un examen de prueba con marcador "SELENIUM-EXA-04"
    Y vuelvo al listado de exámenes
    Y solicito eliminar el examen con marcador "SELENIUM-EXA-04"
    Y confirmo la eliminación en el diálogo
    Entonces el examen con marcador ya no aparece en el listado
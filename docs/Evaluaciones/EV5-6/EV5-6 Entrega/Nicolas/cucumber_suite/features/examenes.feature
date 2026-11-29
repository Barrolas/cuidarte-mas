# language: es
@EXA
Característica: Gestión de exámenes
  Como médico
  Quiero listar y actualizar exámenes
  Para registrar observaciones clínicas

  Antecedentes:
    Dado que la aplicación está disponible en la URL base
    Y que inicié sesión como "medico" con clave "medico"

  @CP-02 @CP-11
  Escenario: EXA-01 Listado de exámenes y apertura de edición
    Cuando abro el listado de exámenes
    Entonces el listado de exámenes está listo
    Cuando abro la edición del primer examen
    Entonces veo el formulario de edición de examen

  @CP-11
  Escenario: EXA-02 Editar observaciones y guardar
    Cuando abro el listado de exámenes
    Y abro la edición del primer examen
    Y escribo observaciones "Selenium CP-11 auto Gherkin"
    Y guardo el examen
    Entonces el guardado se confirma por mensaje o vuelta al listado
# language: es
@RBAC
Característica: Control de acceso por rol (RBAC)
  Como administrador del sistema
  Quiero que cada rol vea solo lo permitido
  Para cumplir confidencialidad y mínimo privilegio

  Antecedentes:
    Dado que la aplicación está disponible en la URL base

  @CP-08
  Escenario: RBAC-01 Médico no accede al panel de usuarios admin
    Dado que inicié sesión como "medico" con clave "medico"
    Cuando navego a la ruta "/usuarios"
    Entonces no veo el panel de gestión de usuarios administrador

  @CP-08
  Escenario: RBAC-02 Admin lista usuarios del seed
    Dado que inicié sesión como "admin" con clave "admin"
    Cuando navego a la ruta "/usuarios"
    Entonces veo la gestión de usuarios con filas del seed

  @CP-12
  Escenario: RBAC-03 Paciente ve Mis Resultados sin menú de administración
    Dado que inicié sesión como "paciente" con clave "paciente"
    Entonces la navegación del paciente muestra resultados sin auditoría ni usuarios
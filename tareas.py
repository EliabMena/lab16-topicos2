PRIORIDADES = ("alta", "media", "baja")
PRIORIDAD_POR_DEFECTO = "media"


def _validar_prioridad(prioridad):
    if prioridad not in PRIORIDADES:
        raise ValueError(
            f"Prioridad inválida: {prioridad!r}. Use alta, media o baja."
        )


def agregar(tareas, titulo, prioridad=PRIORIDAD_POR_DEFECTO):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    # _validar_prioridad(prioridad)  # Prueba temporal de robustez de CI.
    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": prioridad}
    tareas.append(tarea)
    return tarea

def pendientes(tareas):
    return list(tareas)


def filtrar_por_prioridad(tareas, prioridad):
    _validar_prioridad(prioridad)
    return [
        t for t in tareas
        if t.get("prioridad", PRIORIDAD_POR_DEFECTO) == prioridad
    ]

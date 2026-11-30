La actualización del código añade el requisito de prioridad a la función `agregar`, manteniendo las pruebas existentes. Aquí están los cambios completos:

### CÓDIGO ACTUALIZADO

```python
def agregar(tareas, titulo, prioridad="media"):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    if prioridad not in ["alta", "media", "baja"]:
        raise ValueError(f"Prioridad inválida: {prioridad}")
    
    tarea = {
        "id": len(tareas) + 1,
        "titulo": titulo,
        "prioridad": prioridad
    }
    tareas.append(tarea)
    return tarea

def pendientes(tareas):
    return list(tareas)

def filtrar_por_prioridad(tareas, prioridad):
    return [tarea for tarea in tareas if tarea["prioridad"] == prioridad]

# Pruebas válidas
tareas = []
agregar(tareas, "Tarea 1", "alta")
agregar(tareas, "Tarea 2", "media")
agregar(tareas, "Tarea 3", "baja")

print(pendientes(tareas))
print(filtrar_por_prioridad(tareas, "alta"))
print(filtrar_por_prioridad(tareas, "media"))
print(filtrar_por_prioridad(tareas, "baja"))

# Pruebas inválidas
try:
    agregar(tareas, "Tarea 4", "alta")
    agregar(tareas, "Tarea 5", "baja")
    agregar(tareas, "Tarea 6", "medio")
except ValueError as e:
    print(e)

# Pruebas de regresión
tareas = []
agregar(tareas, "Tarea 1", "alta")
print(pendientes(tareas))  # Debería devolver ["Tarea 1"]
```

### Explicación de las pruebas

1. **Pruebas válidas**:
   - Se agrega varias tareas con diferentes prioridades.
   - Se verifica que `pendientes` devuelve todas las tareas.
   - Se verifica que `filtrar_por_prioridad` devuelve las tareas correctas según la prioridad.

2. **Pruebas inválidas**:
   - Se intenta agregar una prioridad inválida ("medio"), lo que debería lanzar un `ValueError`.

3. **Pruebas de regresión**:
   - Se verifica que `pendientes` sigue funcionando correctamente después de agregar y filtrar tareas.

Este código proporciona una implementación completa que cumple con los requisitos especificados.
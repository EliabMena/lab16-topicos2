### Requisitos MCP

1. **Agregar prioridad alta, media o baja; por defecto media**:
   - La función `agregar` debe aceptar una opción adicional `prioridad` con valores predefinidos: "alta", "media", "baja".
   - Por defecto, la prioridad debe ser "media".
   - Si el valor proporcionado no es uno de los tres valores válidos, debe generar un `ValueError`.

2. **Rechazar otra prioridad con `ValueError`**:
   - La función `agregar` debe lanzar un `ValueError` si el valor de `prioridad` no es "alta", "media" o "baja".

3. **Crear `filtrar_por_prioridad(tareas, prioridad)`**:
   - Esta función debe recibir una lista de tareas y una prioridad.
   - Debe devolver una nueva lista conteniendo solo las tareas que tengan la prioridad especificada.

4. **Conservar `agregar(tareas, titulo)` y `pendientes(tareas)`**:
   - La función `pendientes` debe mantener su comportamiento original, devolviendo una lista de todas las tareas.

5. **Agregar pruebas válidas, inválidas y de regresión**:
   - Pruebas válidas: Agregar tareas con diferentes prioridades y verificar que se devuelvan correctamente.
   - Pruebas inválidas: Intentar agregar una prioridad no válida y verificar que se lanze un `ValueError`.
   - Pruebas de regresión: Verificar que la función `pendientes` sigue funcionando correctamente.

### CÓDIGO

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
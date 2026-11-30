### README.md

# Título del Proyecto

Este proyecto es un simple manejador de tareas que permite agregar tareas con diferentes prioridades y filtrarlas por prioridad. A continuación, se describe el propósito, las API disponibles y cómo ejecutar pruebas.

## Propósito

El objetivo del proyecto es facilitar la gestión de tareas, permitiendo agregar y filtrar tareas basándose en su prioridad.

## API

### agregar(tareas, titulo, prioridad="media")

- **Descripción**: Agrega una nueva tarea a la lista de tareas.
- **Parámetros**:
  - `tareas`: Lista de tareas existentes.
  - `titulo`: Título de la tarea a agregar. Se debe proporcionar un título y no puede estar en blanco.
  - `prioridad` (opcional): Prioridad de la tarea. Valores válidos: "alta", "media", "baja". Por defecto, "media".
- **Retorno**: El objeto de la tarea que se acaba de agregar.

### pendientes(tareas)

- **Descripción**: Devuelve una lista de todas las tareas pendientes.
- **Parámetros**:
  - `tareas`: Lista de tareas existentes.
- **Retorno**: Lista de tareas pendientes.

### filtrar_por_prioridad(tareas, prioridad)

- **Descripción**: Filtra las tareas según la prioridad especificada.
- **Parámetros**:
  - `tareas`: Lista de tareas existentes.
  - `prioridad`: Prioridad a filtrar. Valores válidos: "alta", "media", "baja".
- **Retorno**: Lista de tareas que tienen la prioridad especificada.

## Prioridades válidas

Las prioridades válidas son:
- "alta"
- "media"
- "baja"

## Cómo ejecutar pruebas

Para ejecutar las pruebas, siga estos pasos:

1. **Configurar el entorno**:
   - Asegúrate de tener Python instalado en tu sistema.
   - Clona el repositorio del proyecto.

2. **Instalar las dependencias**:
   - Desde la raíz del proyecto, ejecuta el siguiente comando:
     ```bash
     pip install -r requirements.txt
     ```

3. **Ejecutar las pruebas**:
   - En el directorio del proyecto, ejecuta el siguiente comando:
     ```bash
     python -m unittest discover
     ```

## Explicación de las pruebas

### Pruebas válidas

1. **Prueba 1**: Agregar tareas con diferentes prioridades.
   - Se agrega varias tareas con prioridades "alta", "media" y "baja".
   - Se verifica que `pendientes` devuelve todas las tareas.
   - Se verifica que `filtrar_por_prioridad` devuelve las tareas correctas según la prioridad.

2. **Prueba 2**: Intentar agregar una prioridad no válida y verificar que se lanze un `ValueError`.
   - Se intenta agregar una tarea con una prioridad inválida ("medio"), lo que debería lanzar un `ValueError`.

3. **Prueba 3**: Verificar que la función `pendientes` sigue funcionando correctamente después de agregar y filtrar tareas.
   - Se verifica que `pendientes` devuelve las tareas correctas después de agregar y filtrar tareas.

## Código Aprobado

```python
import unittest

# Definición de prioridades y prioridad por defecto
PRIORIDADES = ("alta", "media", "baja")
PRIORIDAD_POR_DEFECTO = "media"

def _validar_prioridad(prioridad):
    if prioridad not in PRIORIDADES:
        raise ValueError(
            f"Prioridad inválida: {prioridad!r}. Use alta, media o baja."
        )


class TestTareas(unittest.TestCase):
    def test_agregar_tarea_valida(self):
        tareas = []
        tarea_agregada = agregar(tareas, "Tarea 1", "alta")
        self.assertIn(tarea_agregada, tareas)
        self.assertEqual(tarea_agregada["titulo"], "Tarea 1")
        self.assertEqual(tarea_agregada["prioridad"], "alta")

        tarea_agregada = agregar(tareas, "Tarea 2", "media")
        self.assertIn(tarea_agregada, tareas)
        self.assertEqual(tarea_agregada["titulo"], "Tarea 2")
        self.assertEqual(tarea_agregada["prioridad"], "media")

        tarea_agregada = agregar(tareas, "Tarea 3", "baja")
        self.assertIn(tarea_agregada, tareas)
        self.assertEqual(tarea_agregada["titulo"], "Tarea 3")
        self.assertEqual(tarea_agregada["prioridad"], "baja")

    def test_agregar_tarea_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            agregar([], "Tarea 1", "medio")

    def test_pendientes(self):
        tareas = []
        tarea1 = agregar(tareas, "Tarea 1", "alta")
        tarea2 = agregar(tareas, "Tarea 2", "media")
        tarea3 = agregar(tareas, "Tarea 3", "baja")

        self.assertEqual(pendientes(tareas), [tarea1, tarea2, tarea3])

    def test_filtrar_por_prioridad(self):
        tareas = []
        tarea1 = agregar(tareas, "Tarea 1", "alta")
        tarea2 = agregar(tareas, "Tarea 2", "media")
        tarea3 = agregar(tareas, "Tarea 3", "baja")

        self.assertEqual(filtrar_por_prioridad(tareas, "alta"), [tarea1])
        self.assertEqual(filtrar_por_prioridad(tareas, "media"), [tarea2])
        self.assertEqual(filtrar_por_prioridad(tareas, "baja"), [tarea3])
        self.assertEqual(filtrar_por_prioridad(tareas, "alta") + filtrar_por_prioridad(tareas, "media") + filtrar_por_prioridad(tareas, "baja"), tareas)

if __name__ == "__main__":
    unittest.main()
```

Este README.md describe el propósito del proyecto, las API disponibles, prioridades válidas, cómo ejecutar pruebas y explica las pruebas que se realizan. El código Aprobado incluye pruebas utilizando la librería `unittest` para asegurar la funcionalidad del manejador de tareas.
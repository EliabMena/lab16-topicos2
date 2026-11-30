import unittest
from tareas import agregar, pendientes, filtrar_por_prioridad

class TestTareas(unittest.TestCase):
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)

    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")

    def test_prioridad_por_defecto(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["prioridad"], "media")

    def test_prioridades_validas(self):
        tareas = []
        for p in ("alta", "media", "baja"):
            with self.subTest(prioridad=p):
                self.assertEqual(agregar(tareas, "T", p)["prioridad"], p)

    def test_prioridad_invalida(self):
        tareas = []
        for p in ("urgente", "Alta", "", None):
            with self.subTest(prioridad=p):
                with self.assertRaises(ValueError):
                    agregar(tareas, "Leer", p)
        self.assertEqual(tareas, [])

    def test_filtrar_por_prioridad(self):
        tareas = []
        agregar(tareas, "A", "alta")
        agregar(tareas, "B", "baja")
        agregar(tareas, "C", "alta")
        agregar(tareas, "D")
        self.assertEqual(
            [t["titulo"] for t in filtrar_por_prioridad(tareas, "alta")],
            ["A", "C"],
        )
        self.assertEqual(
            [t["titulo"] for t in filtrar_por_prioridad(tareas, "media")],
            ["D"],
        )

    def test_filtrar_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            filtrar_por_prioridad([], "critica")

    def test_pendientes_conserva_api(self):
        tareas = []
        agregar(tareas, "Leer")
        copia = pendientes(tareas)
        self.assertEqual(copia, tareas)
        self.assertIsNot(copia, tareas)

if __name__ == "__main__":
    unittest.main()

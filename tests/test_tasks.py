import unittest
from tasks import agregar_tarea, completar_tarea, eliminar_tarea, pendientes


class TestTasks(unittest.TestCase):
    def test_agregar_tarea(self):
        tareas = []
        tarea = agregar_tarea(tareas, "Leer documentación", "Estudio")
        self.assertEqual(tarea["titulo"], "Leer documentación")
        self.assertEqual(tarea["categoria"], "Estudio")
        self.assertFalse(tarea["completada"])

    def test_agregar_tarea_categoria_vacia(self):
        with self.assertRaises(ValueError):
            agregar_tarea([], "Leer documentación", "   ")

    def test_completar_tarea(self):
        tareas = []
        agregar_tarea(tareas, "Practicar")
        completar_tarea(tareas, 1)
        self.assertEqual(pendientes(tareas), [])

    def test_eliminar_tarea(self):
        tareas = []
        tarea = agregar_tarea(tareas, "Practicar")
        agregar_tarea(tareas, "Leer")

        eliminada = eliminar_tarea(tareas, 1)

        self.assertIs(eliminada, tarea)
        self.assertEqual([t["id"] for t in tareas], [2])

    def test_eliminar_tarea_id_inexistente(self):
        tareas = []
        agregar_tarea(tareas, "Practicar")

        with self.assertRaisesRegex(ValueError, "^Tarea no encontrada$"):
            eliminar_tarea(tareas, 2)

        self.assertEqual([t["id"] for t in tareas], [1])

    def test_pendientes_filtra_por_categoria_sin_distinguir_mayusculas(self):
        tareas = []
        agregar_tarea(tareas, "Leer documentación", "Estudio")
        agregar_tarea(tareas, "Preparar laboratorio", "Trabajo")
        resultado = pendientes(tareas, "eSTUDIO")
        self.assertEqual([tarea["titulo"] for tarea in resultado], ["Leer documentación"])

    def test_pendientes_categoria_inexistente(self):
        tareas = []
        agregar_tarea(tareas, "Leer documentación", "Estudio")
        self.assertEqual(pendientes(tareas, "Trabajo"), [])


if __name__ == "__main__":
    unittest.main()

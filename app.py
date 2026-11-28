from tasks import agregar_tarea, completar_tarea, pendientes

tareas = []
agregar_tarea(tareas, "Estudiar agentes cloud", "Estudio")
agregar_tarea(tareas, "Preparar laboratorio", "Preparación")
completar_tarea(tareas, 1)

for tarea in pendientes(tareas, "preparación"):
    print(f'- {tarea["id"]}: {tarea["titulo"]} ({tarea["categoria"]})')

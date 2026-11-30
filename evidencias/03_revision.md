El código proporcionado cumple con los requisitos y se ha probarado con las pruebas proporcionadas. Aquí hay una breve explicación de las pruebas:

1. **test_agregar**: Verifica que se puede agregar una tarea con un título no vacío y con una prioridad válida.

2. **test_titulo_vacio**: Verifica que se lanza un ValueError si el título es vacío.

3. **test_prioridad_por_defecto**: Verifica que la prioridad por defecto es "media".

4. **test_prioridades_validas**: Verifica que se puede agregar una tarea con una prioridad válida.

5. **test_prioridad_invalida**: Verifica que se lanza un ValueError para prioridades inválidas.

6. **test_filtrar_por_prioridad**: Verifica que se puede filtrar tareas por prioridad válida.

7. **test_filtrar_prioridad_invalida**: Verifica que se lanza un ValueError para prioridades inválidas.

8. **test_pendientes_conserva_api**: Verifica que la función pendientes conserva la lista de tareas, es decir, que devuelve una copia de la lista original y no la misma lista.

El código cumple con todos los requisitos y las pruebas se ejecutan exitosamente.
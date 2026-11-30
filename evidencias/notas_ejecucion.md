# Notas de ejecución

- La especificación se encuentra en `specs/SPEC.md`. Se usó la rama `dev` como exige AGENTS.md; no se modificó `main`.
- MCP 2.3.0 usa `mcp.server.mcpserver.MCPServer`; el cliente en memoria `mcp.Client` llamó la herramienta real. La primera generación excedió 120 segundos; con un límite mayor terminó correctamente.
- El plan generado cubre el contrato, los valores, el valor por defecto, el rechazo y las pruebas, pero incluyó código pese a la instrucción de no hacerlo. Ese código no se ejecutó.
- La propuesta sugiere prioridad por defecto, validación y filtro. Se aplicó la especificación aprobada: se descartó su filtro sin validación ni soporte de tareas antiguas, y sus demostraciones con `print` en vez de pruebas unittest. No se ejecutaron comandos del modelo.
- Revisión: las ocho pruebas descritas existen y pasaron. `test_agregar` comprueba únicamente el id, no que pruebe explícitamente una prioridad válida como dice el revisor; las prioridades válidas las cubre `test_prioridades_validas`. El juicio global del revisor no sustituye la revisión humana y no demuestra por sí solo todos los casos.
- Control de seguridad: inicialmente GitHub informó que el repositorio era público; el usuario cambió la visibilidad y se verificó que ahora es privado. No se publicaron las trazas ni los cambios posteriores a la línea base mientras fue público.
- Las salidas originales contienen espacios finales significativos para conservar las trazas y el diff tal como fueron generados; `.gitattributes` excluye solo esos tres archivos de esa comprobación de espacios.
- La sugerencia del documentador inventa un `requirements.txt` y presenta ejemplos de pruebas como si fueran código aprobado. Es solo una propuesta, no se ejecutaron sus comandos y no se creó ningún README.

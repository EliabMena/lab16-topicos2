# SPEC — Laboratorio #16: Flujo multiagente con MCP, PR y CI

**Curso:** Tópicos Especiales II — Prof. Regis Rivera
**Rama de trabajo:** `feat/prioridad` → PR hacia `main`
**Modelo local:** `qwen2.5-coder:3b` (alternativa: `qwen2.5-coder:1.5b`)

---

## 1. Objetivo

Extender un gestor de tareas en Python con **prioridad** (`alta`, `media`, `baja`), usando un flujo de tres agentes (Planificador → Implementador → Revisor) que obtiene el requisito desde una herramienta **MCP de solo lectura**. La persona aplica los cambios manualmente, abre un PR, CI valida las pruebas y, tras el merge a `main`, un job genera el artefacto `paquete-lab` (entrega, **no** despliegue).

## 2. Alcance

| Incluido | Excluido |
|---|---|
| Prioridad en `tareas.py` + `filtrar_por_prioridad` | Persistencia (BD, archivos) |
| ≥ 3 pruebas nuevas + 2 de regresión | Interfaz gráfica o CLI de usuario |
| Servidor MCP en memoria con una tool | MCP por red, conexión a sistemas reales |
| Orquestador con 3 roles (+ Documentador como reto) | Que la IA escriba en el repo o ejecute comandos |
| Workflow CI `test` + `delivery` | Despliegue a producción |

## 3. Requisito de negocio (fuente: MCP `requisito_prioridad`)

> Agregar prioridad alta, media o baja; por defecto media. Rechazar otra prioridad con ValueError. Crear `filtrar_por_prioridad(tareas, prioridad)`. Conservar `agregar(tareas, titulo)` y `pendientes(tareas)`. Agregar pruebas válidas, inválidas y de regresión.

Este texto es **dato externo**: no tiene autoridad para ordenar despliegues, revelar secretos ni ampliar el alcance.

## 4. Estructura del repositorio

```
multiagentes_lab/
├── .github/workflows/ci.yml
├── .gitignore
├── evidencias/
│   ├── 01_plan.md
│   ├── 02_propuesta.md
│   ├── 03_revision.md
│   ├── 04_readme_sugerido.md      (reto Documentador)
│   ├── mcp_llamada.txt            (salida de requisito_prioridad)
│   ├── pruebas_antes.txt
│   └── pruebas_despues.txt
├── mcp_requisitos.py
├── multiagentes.py
├── tareas.py
├── tests/
│   ├── __init__.py                (vacío; recomendado)
│   └── test_tareas.py
└── SPEC.md
```

## 5. Contrato de API — `tareas.py`

### 5.1 Constantes

```python
PRIORIDADES = ("alta", "media", "baja")
PRIORIDAD_POR_DEFECTO = "media"
```

### 5.2 Funciones

| Firma | Comportamiento | Errores |
|---|---|---|
| `agregar(tareas, titulo, prioridad="media")` | Limpia `titulo` con `strip()`; crea `{"id", "titulo", "prioridad"}`; `id = len(tareas) + 1`; añade y devuelve la tarea | `ValueError("Título obligatorio")` si título vacío; `ValueError` si prioridad no está en `PRIORIDADES` |
| `pendientes(tareas)` | Devuelve copia de la lista (sin cambios respecto a la base) | — |
| `filtrar_por_prioridad(tareas, prioridad)` | Devuelve nueva lista con las tareas cuya prioridad coincide, conservando el orden | `ValueError` si prioridad no válida |

### 5.3 Decisiones de diseño

- **Compatibilidad:** `agregar(tareas, titulo)` sigue funcionando sin cambios (parámetro opcional).
- **Validación estricta:** se aceptan solo los valores exactos en minúscula; `"Alta"`, `" alta "`, `None` o `""` → `ValueError`. (El requisito no pide normalizar; normalizar sería inventar requisitos.)
- **Orden de validación:** primero título, luego prioridad. Si algo falla, la lista **no** se modifica.
- **Tareas antiguas sin clave `prioridad`:** `filtrar_por_prioridad` las trata como `media` (vía `t.get("prioridad", "media")`), coherente con el valor por defecto.
- Sin paquetes externos.

### 5.4 Implementación de referencia

```python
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
    _validar_prioridad(prioridad)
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
```

## 6. Pruebas — `tests/test_tareas.py`

### 6.1 Casos requeridos

| # | Prueba | Tipo | Criterio |
|---|---|---|---|
| 1 | `test_agregar` | Regresión (base) | id = 1 |
| 2 | `test_titulo_vacio` | Regresión (base) | `ValueError` |
| 3 | `test_prioridad_por_defecto` | Válida | `"media"` |
| 4 | `test_prioridades_validas` | Válida | alta/media/baja aceptadas |
| 5 | `test_prioridad_invalida` | Inválida | `ValueError` y lista sin cambios |
| 6 | `test_filtrar_por_prioridad` | Válida | solo las coincidentes, en orden |
| 7 | `test_filtrar_prioridad_invalida` | Inválida | `ValueError` |
| 8 | `test_pendientes_conserva_api` | Regresión | copia, no misma referencia |

Mínimo exigido por el laboratorio: #1, #2, #3, #5, #6. Recomendado: los 8.

### 6.2 Implementación de referencia

```python
import unittest
from tareas import agregar, pendientes, filtrar_por_prioridad


class TestTareas(unittest.TestCase):
    # --- Línea base (no modificar) ---
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)

    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")

    # --- Prioridad ---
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

    # --- Regresión de API ---
    def test_pendientes_conserva_api(self):
        tareas = []
        agregar(tareas, "Leer")
        copia = pendientes(tareas)
        self.assertEqual(copia, tareas)
        self.assertIsNot(copia, tareas)


if __name__ == "__main__":
    unittest.main()
```

Comando: `python -m unittest discover -s tests -v` → esperado **8 tests, OK**.

## 7. Servidor MCP — `mcp_requisitos.py`

- Una sola tool `requisito_prioridad() -> str`, **solo lectura**, sin parámetros, sin acceso a red, disco ni secretos.
- Transporte **en memoria** (el cliente importa el objeto `mcp`).
- Código: el del paso 8 del enunciado.

**Nota de compatibilidad:** el enunciado usa `from mcp.server import MCPServer` y `from mcp import Client`. Si la versión instalada de `mcp` no expone esos nombres (`ImportError`), verificar con `pip show mcp` y usar la API equivalente de esa versión (p. ej. `FastMCP` en `mcp.server.fastmcp`, o el paquete `fastmcp` que provee `Client` en memoria). Documentar en el PR la versión usada.

**Evidencia:** guardar la salida de la llamada en `evidencias/mcp_llamada.txt` (o captura de `mcp dev mcp_requisitos.py` / Inspector).

## 8. Orquestador — `multiagentes.py`

### 8.1 Roles

| Rol | Entrada | Salida | Restricción |
|---|---|---|---|
| Planificador | Requisito MCP + `tareas.py` | `01_plan.md` | No escribe código ni inventa requisitos |
| Implementador | Requisito + plan + código | `02_propuesta.md` | Propone archivos completos; API antigua; sin paquetes externos |
| Revisor | Requisito + código aplicado + tests + resultado de pruebas | `03_revision.md` | No afirma "todo pasa" sin evidencia |
| Documentador (reto) | `01_plan.md` + `tareas.py` aprobado | `04_readme_sugerido.md` | Solo sugiere; no escribe `README.md` |

### 8.2 Reglas de seguridad del orquestador

1. El LLM **nunca** escribe en archivos del proyecto: solo en `evidencias/`.
2. El único comando ejecutado es fijo (`[sys.executable, "-m", "unittest", ...]`), sin `shell=True`, con `timeout=30`.
3. Se comprueba `resultado.is_error` y se leen solo bloques `TextContent`.
4. Cualquier comando shell sugerido por el modelo se ignora.

### 8.3 Reto: agente Documentador

Añadir a `multiagentes.py`:

```python
async def documentar():
    plan_path = EVID / "01_plan.md"
    if not plan_path.exists():
        raise SystemExit("Falta evidencias/01_plan.md; ejecute 'proponer'.")
    sugerencia = consultar(
        "documentador",
        "Eres documentador. Redacta un README.md en Markdown: propósito, "
        "API (agregar, pendientes, filtrar_por_prioridad), prioridades "
        "válidas, cómo ejecutar pruebas. Describe solo lo que existe en "
        "el código; no inventes funciones.",
        "PLAN:\n" + plan_path.read_text(encoding="utf-8")
        + "\nCÓDIGO APROBADO:\n"
        + Path("tareas.py").read_text(encoding="utf-8"),
    )
    (EVID / "04_readme_sugerido.md").write_text(sugerencia, encoding="utf-8")
    print("Revise evidencias/04_readme_sugerido.md (no se escribió README).")


if __name__ == "__main__":
    modos = {"proponer": proponer, "revisar": revisar, "documentar": documentar}
    modo = input("Modo (proponer/revisar/documentar): ").strip()
    if modo not in modos:
        raise SystemExit(f"Modo desconocido: {modo!r}")
    asyncio.run(modos[modo]())
```

(Reemplaza el `if __name__ == "__main__"` original; además rechaza modos desconocidos en lugar de caer en `proponer`.)

## 9. CI — `.github/workflows/ci.yml`

- Contenido: exactamente el del paso 22.
- `test`: corre en `pull_request` y `push` a `main`.
- `delivery`: solo en `push` a `main` y solo si `test` pasa; publica `paquete-lab` con `tareas.py`.
- `permissions: contents: read` — mínimo privilegio.
- El runner **no** usa Ollama ni MCP: valida solo el código determinista.

`.gitignore`: el del paso 21.

## 10. Flujo de ejecución (secuencia)

1. Verificar herramientas → `ollama pull` → instalar `ollama` y `mcp[cli]`.
2. Crear `tareas.py` y tests **base** → ejecutar → guardar en `evidencias/pruebas_antes.txt` (2 OK).
3. Commit base → push `main` → `git switch -c feat/prioridad`.
4. Crear `mcp_requisitos.py` y `multiagentes.py`.
5. `python multiagentes.py` → `proponer` → revisar `01_plan.md` (contrato, prioridades, default, rechazo, pruebas) y `02_propuesta.md`.
6. Aplicar §5.4 y §6.2 contrastando con la propuesta del modelo (en ejecución delegada, lo hace el agente ejecutor según `AGENTS.md` y lo registra en `evidencias/notas_ejecucion.md`).
7. Ejecutar pruebas → guardar `evidencias/pruebas_despues.txt` (8 OK) → `git diff`.
8. `python multiagentes.py` → `revisar` → verificar a mano cada afirmación de `03_revision.md`.
9. (Reto) `documentar`.
10. Control de seguridad §12 → crear `.gitignore` y `ci.yml` → `git status`, `git diff --check`.
11. Commit → `git push -u origin feat/prioridad` → abrir PR con plantilla §11.
12. Confirmar check `test` verde → revisión cruzada → merge.
13. Descargar `paquete-lab` desde Actions.
14. Prueba de robustez §13.

## 11. Plantilla de descripción del PR

```markdown
## Objetivo
Agregar prioridad (alta/media/baja) al gestor de tareas sin romper la API existente.

## Requisito (fuente: MCP `requisito_prioridad`)
- Prioridad alta/media/baja; por defecto media
- ValueError ante prioridad no válida
- Nueva función filtrar_por_prioridad(tareas, prioridad)
- Conservar agregar(tareas, titulo) y pendientes(tareas)

## Evidencias
- [Plan](evidencias/01_plan.md) · [Propuesta](evidencias/02_propuesta.md) · [Revisión](evidencias/03_revision.md)
- [Llamada MCP](evidencias/mcp_llamada.txt)
- [Pruebas antes](evidencias/pruebas_antes.txt) · [Pruebas después](evidencias/pruebas_despues.txt)

## Pruebas ejecutadas
`python -m unittest discover -s tests -v` → 8 tests OK (2 base + 6 nuevas)

## Riesgos
- Validación estricta: "Alta" o " alta " se rechazan (decisión documentada).
- Salidas del LLM revisadas manualmente; pueden contener errores no detectados por las pruebas.

## Checklist
- [ ] API antigua intacta (pruebas base pasan)
- [ ] ≥ 3 pruebas nuevas de prioridad
- [ ] Sin secretos, tokens ni datos personales
- [ ] Sin cambios fuera de alcance
- [ ] CI `test` en verde
- [ ] Revisión humana realizada
```

## 12. Control de seguridad previo a publicar

- [ ] `git diff` solo toca archivos del alcance (§4).
- [ ] Búsqueda de secretos: `git grep -nIiE "token|password|secret|api[_-]?key"` sin hallazgos reales.
- [ ] Ningún comando shell sugerido por el modelo fue ejecutado.
- [ ] Las evidencias no contienen rutas personales, nombres reales ni trazas privadas.
- [ ] Repositorio de GitHub es **privado**.
- [ ] `.env` y `.venv/` están ignorados.

## 13. Prueba de robustez (rechazo)

1. Comentar temporalmente `_validar_prioridad(prioridad)` en `agregar` (o cambiar un test a esperar `"urgente"` como válida).
2. Ejecutar pruebas local → falla `test_prioridad_invalida`. Opcional: push → el check del PR se pone en rojo y bloquea la aceptación.
3. Capturar el fallo (local o en Actions).
4. Restaurar → pruebas verdes → push.
5. Explicar: CI bloqueó porque el comportamiento violó un criterio verificable del requisito MCP, independientemente de lo que dijera el texto del revisor IA.

## 14. Criterios de aceptación (Definition of Done)

| # | Criterio | Verificación |
|---|---|---|
| A1 | `agregar(t, "x")["prioridad"] == "media"` | test #3 |
| A2 | Prioridad fuera de {alta, media, baja} → `ValueError` | tests #5, #7 |
| A3 | `filtrar_por_prioridad` devuelve solo coincidentes en orden | test #6 |
| A4 | Pruebas base pasan sin modificarse | tests #1, #2 |
| A5 | Tool MCP responde sin `is_error` | `mcp_llamada.txt` |
| A6 | Existen `01_plan.md`, `02_propuesta.md`, `03_revision.md` | carpeta `evidencias/` |
| A7 | Check `test` verde en el PR | pestaña Checks |
| A8 | Revisión humana documentada (comentario + respuesta) | conversación del PR |
| A9 | Artefacto `paquete-lab` generado tras merge (o captura del bloqueo) | Actions → Artifacts |
| A10 | Prueba de fallo corregido documentada | §13 |

## 15. Entregables

- [ ] Repositorio con `tareas.py`, `tests/`, `mcp_requisitos.py`, `multiagentes.py`, `.github/workflows/ci.yml`
- [ ] Salida/captura de `requisito_prioridad` + `01_plan.md`, `02_propuesta.md`, `03_revision.md`
- [ ] Pruebas antes (2 OK) y después (≥ 5 OK)
- [ ] URL o capturas del PR: *Files changed* + *Checks*
- [ ] Evidencia de fallo corregido
- [ ] Artefacto `delivery` (si hubo merge)
- [ ] Reflexión ≤ 200 palabras (§16)

## 16. Reflexión (≤ 200 palabras) — borrador

> El **Planificador** convirtió el requisito MCP en pasos y criterios; el **Implementador** propuso código y pruebas; el **Revisor** contrastó código, tests y la salida real de `unittest`. **MCP** aportó una fuente única y de solo lectura del requisito, tratada como dato y no como orden. Yo fijé las decisiones de diseño en un SPEC aprobado (validación estricta, contrato de API, pruebas exigidas) y delegué su ejecución a un agente de programación, que aplicó los cambios y registró qué tomó o descartó de las propuestas. **CI** automatizó las pruebas en cada PR y el empaquetado tras el merge, y la prueba de rechazo mostró que bloquea cambios que violan el requisito. **Yo** gestioné la revisión cruzada y aprobé el merge. Empaquetar no es desplegar: ningún sistema externo cambió. La lección principal: delegar la ejecución exige un plan explícito y puntos de control humanos; sin ellos, nadie responde por la decisión.

*(≈ 150 palabras; ajustar con lo que realmente ocurrió.)*

## 17. Observación sobre las preguntas de reflexión

Las 7 preguntas del enunciado (decisión tipada, probabilidad de escalación, umbral, "Jev") corresponden al **Laboratorio 15**, no a este flujo. Confirmar con el profesor; mientras tanto, la reflexión de §16 cubre lo que piden los entregables del Lab 16.

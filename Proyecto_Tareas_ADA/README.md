# Gestor de Tareas con Montículo y Árbol AVL

Sistema de gestión de tareas para una aplicación de productividad. Combina un
**montículo binario (min-heap)** para obtener rápidamente la tarea más urgente y
un **árbol AVL** para indexar las tareas por su identificador único.
Ambas estructuras están implementadas desde cero, sin `heapq` ni librerías externas.

> **Estado del proyecto:** en desarrollo (Bloques 1 y 2 de 8 completados).

## Integrantes

- Jairo A. Tegue 2416227

## Requisitos

- Python 3.9 o superior
- Sin dependencias externas (solo librería estándar: `dataclasses`, `datetime`, `typing`)

## Estructura del proyecto

```
Proyecto_Tareas_ADA/
├── README.md
├── gestor_tareas/
│   ├── __init__.py
│   ├── tarea.py          # Modelo Tarea y criterio de urgencia
│   └── monticulo.py      # Min-heap (cola de prioridad)
└── pruebas/
    ├── __init__.py
    ├── prueba_bloque1.py # Pruebas del modelo Tarea
    └── prueba_bloque2.py # Pruebas del montículo
```

## Modelo de datos: `Tarea`

Cada tarea tiene:

| Campo               | Tipo   | Descripción                          |
|---------------------|--------|--------------------------------------|
| `id`                | `int`  | Identificador único                  |
| `descripcion`       | `str`  | Texto de la tarea (no puede ser vacío) |
| `prioridad`         | `str`  | `"alta"`, `"media"` o `"baja"`       |
| `fecha_vencimiento` | `date` | Fecha límite                         |

La tarea se valida al construirse, por lo que no puede existir una `Tarea` inválida.

### Criterio de urgencia

El montículo es un **min-heap**: *menor clave = más urgente*. La clave es la tupla:

```
(rango_prioridad, fecha_vencimiento, id)
```

- `rango_prioridad`: alta = 0, media = 1, baja = 2.
- Entre tareas con la misma prioridad, vence antes = más urgente.
- El `id` actúa como último desempate y garantiza que nunca haya dos claves iguales.

## Montículo de prioridad (`MonticuloDePrioridad`)

Min-heap implementado sobre una lista de Python (árbol binario completo sin
punteros). Con índices base 0:

```
hijo izquierdo de i = 2*i + 1
hijo derecho de i   = 2*i + 2
padre de i          = (i - 1) // 2
```

**Invariante:** todo padre es más urgente (o igual) que sus dos hijos.

| Operación                | Método                   | Complejidad |
|--------------------------|--------------------------|-------------|
| Insertar una tarea       | `insertar(tarea)`        | O(log n)    |
| Extraer la más urgente   | `extraer_mas_urgente()`  | O(log n)    |
| Consultar la más urgente | `ver_mas_urgente()`      | O(1)        |

Internamente usa `_subir` (sift-up) tras insertar y `_bajar` (sift-down) tras extraer.
El método `_es_valido()` comprueba el invariante completo y se usa solo en pruebas.

## Cómo ejecutar las pruebas

Desde la carpeta raíz del proyecto (`Proyecto_Tareas_ADA/`):

```
python -m pruebas.prueba_bloque1
python -m pruebas.prueba_bloque2
```

Cada una debe terminar mostrando `Bloque N: todas las pruebas pasaron`.

## Cómo ejecutar la aplicación

_Próximamente: la interfaz gráfica (Tkinter) se agregará en el Bloque 8._


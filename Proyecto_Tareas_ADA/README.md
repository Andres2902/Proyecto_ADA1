# Gestor de Tareas con Montículo y Árbol AVL

Sistema de gestión de tareas para una aplicación de productividad. Combina un **montículo binario (min-heap)** para obtener rápidamente la tarea más urgente y un **árbol AVL** para indexar las tareas por su identificador único. Ambas estructuras están implementadas desde cero, sin `heapq` ni librerías externas.

> **Estado del proyecto:** Completado (Bloques 1 a 8 de 8).

## Integrantes

- Jairo A. Tegue — 2416227
- Nicolas Velasco — 2521994
- Daniel Toro — 2521005

## Requisitos

- Python 3.9 o superior
- `tkinter` (incluido en Python estándar; en Arch Linux instalar paquete `tk`: `sudo pacman -S tk`)

## Estructura del proyecto

```
Proyecto_Tareas_ADA/
├── README.md
├── main.py                   # Punto de entrada de la interfaz gráfica
├── gestor_tareas/
│   ├── __init__.py
│   ├── tarea.py              # Modelo Tarea y criterio de urgencia
│   ├── monticulo.py          # Min-heap (cola de prioridad)
│   ├── arbol_avl.py          # Índice AVL por id (inserción, búsqueda y eliminación)
│   ├── gestor.py             # Coordinación sincronizada entre Heap y AVL
│   └── gui.py                # Interfaz gráfica en Tkinter
└── pruebas/
    ├── __init__.py
    ├── prueba_bloque1.py     # Pruebas del modelo Tarea
    ├── prueba_bloque2.py     # Pruebas de inserción y extracción del montículo
    ├── prueba_bloque3.py     # Pruebas de eliminación y seguimiento de posiciones
    ├── prueba_bloque4.py     # Pruebas de búsqueda por id en el árbol
    ├── prueba_bloque5a.py    # Pruebas de alturas y factor de balance
    ├── prueba_bloque5b.py    # Pruebas de rotaciones y reequilibrio
    ├── prueba_bloque5c.py    # Pruebas de inserción e ids duplicados
    ├── prueba_bloque6a.py    # Pruebas de eliminación en AVL (0, 1 y 2 hijos)
    ├── prueba_bloque6b.py    # Pruebas de rotaciones tras eliminación en AVL
    ├── prueba_bloque7.py     # Pruebas de integración sincronizada (GestorDeTareas)
    └── prueba_bloque8.py     # Los 4 casos de prueba exigidos en el enunciado
```

## Arquitectura y módulos (Bloques 1 a 8)

- **Modelo `Tarea` (`tarea.py` — Bloque 1):** Valida `id`, `descripcion`, `prioridad` (`alta`, `media`, `baja`) y `fecha_vencimiento`. Usa la clave de urgencia `(rango_prioridad, fecha_vencimiento, id)` y rastrea `posicion_en_monticulo` en O(1).
- **Montículo de prioridad (`monticulo.py` — Bloques 2 y 3):** Min-heap sobre lista con `_subir` y `_bajar` en O(log n) para insertar, extraer la tarea más urgente y eliminar por posición.
- **Árbol AVL (`arbol_avl.py` — Bloques 4, 5 y 6):** Indexa las tareas por `id` único con búsqueda, inserción y eliminación (0, 1 o 2 hijos mediante sucesor inorden) y rotaciones `LL`, `RR`, `LR`, `RL` en O(log n).
- **Gestor sincronizado (`gestor.py` — Bloque 7):** `GestorDeTareas` coordina el Min-Heap y el Árbol AVL al agregar, actualizar, completar la tarea más urgente o eliminar por `id`.
- **Interfaz gráfica (`gui.py` / `main.py` — Bloque 8):** Aplicación en Tkinter con vistas en tiempo real del montículo, recorrido inorden del AVL, estructura balanceada y botones de prueba.

## Cómo ejecutar la aplicación

Desde la carpeta `Proyecto_Tareas_ADA/`:

```bash
python main.py
```

## Cómo ejecutar las pruebas

Desde la carpeta `Proyecto_Tareas_ADA/`:

```bash
python -m pruebas.prueba_bloque1
python -m pruebas.prueba_bloque2
python -m pruebas.prueba_bloque3
python -m pruebas.prueba_bloque4
python -m pruebas.prueba_bloque5a
python -m pruebas.prueba_bloque5b
python -m pruebas.prueba_bloque5c
python -m pruebas.prueba_bloque6a
python -m pruebas.prueba_bloque6b
python -m pruebas.prueba_bloque7
python -m pruebas.prueba_bloque8
```

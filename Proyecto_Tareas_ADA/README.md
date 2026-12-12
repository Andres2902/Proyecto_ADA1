# Gestor de Tareas con Montículo y Árbol AVL

Sistema de gestión de tareas para una aplicación de productividad. Combina un
**montículo binario (min-heap)** para obtener rápidamente la tarea más urgente y
un **árbol AVL** para indexar las tareas por su identificador único.
Ambas estructuras están implementadas desde cero, sin `heapq` ni librerías externas.

> **Estado del proyecto:** en desarrollo (Bloques 1 a 4 de 8 completados; partes 5A y 5B completadas, parte 5C pendiente).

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
│   ├── monticulo.py      # Min-heap (cola de prioridad)
│   └── arbol_avl.py      # Nodos, búsqueda, alturas, balance y rotaciones
└── pruebas/
    ├── __init__.py
    ├── prueba_bloque1.py # Pruebas del modelo Tarea
    ├── prueba_bloque2.py # Pruebas de inserción y extracción del montículo
    ├── prueba_bloque3.py # Pruebas de eliminación y seguimiento de posiciones
    ├── prueba_bloque4.py # Pruebas de búsqueda por id en el árbol
    ├── prueba_bloque5a.py # Pruebas de alturas y factor de balance
    └── prueba_bloque5b.py # Pruebas de rotaciones y reequilibrio
```

## Modelo de datos: `Tarea`

Cada tarea tiene:

| Campo                   | Tipo   | Descripción                                              |
|-------------------------|--------|----------------------------------------------------------|
| `id`                    | `int`  | Identificador único                                      |
| `descripcion`           | `str`  | Texto de la tarea (no puede ser vacío)                   |
| `prioridad`             | `str`  | `"alta"`, `"media"` o `"baja"`                           |
| `fecha_vencimiento`     | `date` | Fecha límite                                             |
| `posicion_en_monticulo` | `int`  | Posición actual en el heap (`-1` si no está en ninguno)  |

La tarea se valida al construirse, por lo que no puede existir una `Tarea` inválida.

> `posicion_en_monticulo` la gestiona exclusivamente el montículo: no se pasa al
> crear la tarea ni se edita a mano. Permite localizar una tarea dentro del heap
> sin recorrerlo.

> **Importante:** no se debe modificar la `prioridad` ni la `fecha_vencimiento` de una
> tarea que ya está en el montículo. Para actualizarla se usa
> eliminar + modificar + insertar.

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

**Invariantes:**
1. Todo padre es más urgente (o igual) que sus dos hijos.
2. Cada tarea conoce su posición real: `elementos[i].posicion_en_monticulo == i`.

| Operación                | Método                   | Complejidad |
|--------------------------|--------------------------|-------------|
| Insertar una tarea       | `insertar(tarea)`        | O(log n)    |
| Extraer la más urgente   | `extraer_mas_urgente()`  | O(log n)    |
| Eliminar una tarea       | `eliminar(tarea)`        | O(log n)    |
| Consultar la más urgente | `ver_mas_urgente()`      | O(1)        |

Internamente usa `_subir` (sift-up) y `_bajar` (sift-down). Todo movimiento de
elementos pasa por `_intercambiar`, que mantiene sincronizadas las posiciones.
El método `_es_valido()` comprueba ambos invariantes y se usa solo en pruebas.

### Eliminación en una posición cualquiera

La tarea a eliminar se intercambia con la última, se quita la última y el
elemento que llegó a esa posición se repara. Como proviene de otra rama del
árbol, puede ser más urgente que su nuevo padre (hay que **subir**) o menos
urgente que sus nuevos hijos (hay que **bajar**); por eso se llaman ambas
reparaciones y solo una de ellas moverá algo.

La eliminación **por `id`** combinará las dos estructuras:

```
AVL.buscar(id) → Tarea → heap.eliminar(tarea)
     O(log n)                 O(log n)
```

El heap no busca por `id` (sería O(n)): recibe la tarea que le entrega el AVL.

## Árbol AVL: nodos y búsqueda por id — Bloque 4

Se implementó la base del árbol AVL en `gestor_tareas/arbol_avl.py`:

- `NodoAVL`: almacena una referencia a la tarea, sus hijos izquierdo y derecho y su altura.
- `ArbolAVL`: comienza vacío, con su raíz en `None`.
- `buscar(id_buscado)`: devuelve la tarea original si encuentra el id, o `None` si no existe.

### Criterio de búsqueda

El árbol se ordena exclusivamente por id, no por prioridad:

- Los ids menores se buscan en el subárbol izquierdo.
- Los ids mayores se buscan en el subárbol derecho.
- Si el id coincide, se devuelve la misma tarea almacenada, sin copiarla.

Esto permitirá que el AVL encuentre una tarea y el montículo la elimine utilizando
su posición registrada.

### Alturas y complejidad

Se utiliza altura 0 para un subárbol vacío y altura 1 para una hoja.

La búsqueda cuesta O(h), donde h es la altura del árbol. Cuando se implemente el
mantenimiento del equilibrio AVL, será O(log n).

### Pruebas del bloque

En `pruebas/prueba_bloque4.py` se comprueba la búsqueda en un árbol vacío, en la
raíz y en ambos subárboles, además de ids inexistentes y la identidad de las
tareas devueltas.

### Pendiente

Las pruebas todavía construyen el árbol manualmente. Las alturas y las rotaciones
ya están implementadas como auxiliares (partes 5A y 5B). Quedan pendientes la
inserción y la eliminación con actualización de alturas y reequilibrio automático.

## Bloque 5A: alturas y factor de balance

Se añadieron tres métodos auxiliares a `ArbolAVL`:

- `_altura(nodo)`: consulta la altura almacenada; devuelve 0 si el nodo es `None`.
- `_actualizar_altura(nodo)`: recalcula la altura de un nodo usando las de sus hijos.
- `_factor_balance(nodo)`: devuelve la altura izquierda menos la altura derecha.

### Fórmulas y convenciones

```text
altura de un subárbol vacío = 0
altura de una hoja = 1
altura de un nodo = 1 + max(altura izquierda, altura derecha)
factor de balance = altura izquierda - altura derecha
```

Un nodo está equilibrado si su balance es -1, 0 o 1. Un valor mayor que 1 indica
desequilibrio hacia la izquierda; uno menor que -1, hacia la derecha.
La condición debe cumplirse en todos los nodos para que el árbol sea AVL.

Las alturas se actualizan desde los hijos hacia los padres. Cada método cuesta
O(1), porque utiliza alturas almacenadas y no recorre los subárboles.
Consultar o actualizar estas medidas no reequilibra el árbol.

### Pruebas y siguientes partes

`pruebas/prueba_bloque5a.py` comprueba la altura del árbol vacío y de una hoja,
la actualización de alturas de abajo hacia arriba y los balances 0, +1, +2 y -2.

Las partes 5A y 5B están completadas. El Bloque 5 sigue en progreso:

- **5B (completada):** rotaciones y reparación de desequilibrios LL, RR, LR y RL.
- **5C (pendiente):** inserción por id con actualización de alturas y reequilibrio automático.

## Bloque 5B: rotaciones y reequilibrio

Se añadieron tres métodos auxiliares a `ArbolAVL`:

- `_rotar_derecha(nodo)`: eleva el hijo izquierdo y devuelve la nueva raíz del subárbol.
- `_rotar_izquierda(nodo)`: eleva el hijo derecho y devuelve la nueva raíz del subárbol.
- `_reequilibrar(nodo)`: actualiza la altura y elige una reparación según los balances.

| Caso | Reparación |
|------|------------|
| LL | Rotación derecha en el nodo desequilibrado. |
| RR | Rotación izquierda en el nodo desequilibrado. |
| LR | Rotación izquierda en el hijo izquierdo y derecha en el nodo. |
| RL | Rotación derecha en el hijo derecho y izquierda en el nodo. |

Las rotaciones conservan el orden por id, las referencias a las tareas y el
subárbol intermedio. Primero se actualiza la altura del nodo que baja y después
la del que sube. Quien llama debe guardar la raíz devuelta para reconectarla
con el resto del árbol.

Cada rotación cuesta O(1). El auxiliar de reequilibrio supone que los subárboles
hijos están equilibrados y tienen alturas correctas; no repara un árbol
arbitrariamente desequilibrado de una sola vez. En la parte 5C se integrará
con la inserción, recorriendo el camino de regreso desde la hoja hacia la raíz.

### Pruebas de la parte 5B

`pruebas/prueba_bloque5b.py` comprueba los cuatro casos, la raíz y los hijos
resultantes, sus alturas, sus balances y la identidad de las tareas recuperadas.
También verifica que ambas rotaciones conservan el subárbol intermedio.

## Cómo ejecutar las pruebas

Desde la carpeta raíz del proyecto (`Proyecto_Tareas_ADA/`):

```
python -m pruebas.prueba_bloque1
python -m pruebas.prueba_bloque2
python -m pruebas.prueba_bloque3
python -m pruebas.prueba_bloque4
python -m pruebas.prueba_bloque5a
python -m pruebas.prueba_bloque5b
```

Cada una debe terminar mostrando `Bloque N: todas las pruebas pasaron`.
Para la parte 5A, el mensaje es `Bloque 5A: todas las pruebas pasaron`.
Para la parte 5B, el mensaje es `Bloque 5B: todas las pruebas pasaron`.

## Cómo ejecutar la aplicación

_Próximamente: la interfaz gráfica (Tkinter) se agregará en el Bloque 8._


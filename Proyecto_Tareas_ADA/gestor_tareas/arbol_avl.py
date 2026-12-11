from dataclasses import dataclass
from typing import Optional
from gestor_tareas.tarea import Tarea


# Un nodo contiene la tarea original, no una copia.
# Así el AVL puede devolver el objeto cuya posición mantiene el heap.
@dataclass
class NodoAVL:
    tarea: Tarea

    # None representa la ausencia de un hijo.
    # Las comillas permiten referirnos a la clase que estamos definiendo.
    izquierdo: Optional["NodoAVL"] = None
    derecho: Optional["NodoAVL"] = None

    # Un nodo recién creado, sin hijos, es una hoja.
    altura: int = 1

class ArbolAVL:
    def __init__(self):
        # Un árbol vacío no tiene raíz.
        # Desde esta referencia podremos alcanzar todos sus nodos.
        self._raiz: Optional[NodoAVL] = None

    def buscar(self, id_buscado: int) -> Optional[Tarea]:
        # Empezamos en la raíz; cada comparación descarta un subárbol.
        actual = self._raiz

        # Llegar a None significa que agotamos la única ruta posible.
        while actual is not None:
            if id_buscado == actual.tarea.id:
                # Devolvemos la tarea original para poder usarla en el heap.
                return actual.tarea

            if id_buscado < actual.tarea.id:
                # Todos los ids de la derecha son demasiado grandes.
                actual = actual.izquierdo
            else:
                # Como ya descartamos la igualdad, el id buscado es mayor.
                actual = actual.derecho

        # No encontrar un id es un resultado normal, no una excepción.
        return None
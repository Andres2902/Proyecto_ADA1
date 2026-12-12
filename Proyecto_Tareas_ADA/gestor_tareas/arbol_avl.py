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

    def _altura(self, nodo: Optional[NodoAVL]) -> int:
        # Un enlace vacío también necesita una altura para usar la fórmula
        # sin escribir casos especiales cada vez que falte un hijo.
        if nodo is None:
            return 0

        # Consultamos la altura almacenada, sin recorrer todo el subárbol.
        return nodo.altura

    def _actualizar_altura(self, nodo: NodoAVL) -> None:
        # Las alturas de los hijos deben estar actualizadas antes de usarlas.
        altura_izquierda = self._altura(nodo.izquierdo)
        altura_derecha = self._altura(nodo.derecho)

        # Contamos el nodo actual y el camino más largo de sus dos hijos.
        nodo.altura = 1 + max(altura_izquierda, altura_derecha)

    def _factor_balance(self, nodo: NodoAVL) -> int:
        # El signo indica qué lado es más alto:
        # positivo = izquierda; negativo = derecha.
        return self._altura(nodo.izquierdo) - self._altura(nodo.derecho)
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

    def _rotar_derecha(self, nodo: NodoAVL) -> NodoAVL:
        # El hijo izquierdo será la nueva raíz de este subárbol.
        nueva_raiz = nodo.izquierdo
        if nueva_raiz is None:
            raise ValueError("La rotación derecha requiere un hijo izquierdo")

        # Guardamos el subárbol intermedio antes de modificar los enlaces.
        intermedio = nueva_raiz.derecho

        # La antigua raíz baja; el intermedio ocupa el espacio que queda.
        nueva_raiz.derecho = nodo
        nodo.izquierdo = intermedio

        # Primero actualizamos el nodo que bajó.
        # La altura de la nueva raíz depende de su altura ya corregida.
        self._actualizar_altura(nodo)
        self._actualizar_altura(nueva_raiz)

        # Quien llamó debe reconectar esta raíz con el resto del árbol.
        return nueva_raiz

    def _rotar_izquierda(self, nodo: NodoAVL) -> NodoAVL:
        # Es el caso simétrico: ahora sube el hijo derecho.
        nueva_raiz = nodo.derecho
        if nueva_raiz is None:
            raise ValueError("La rotación izquierda requiere un hijo derecho")

        # Este subárbol tiene ids entre la antigua raíz y la nueva.
        intermedio = nueva_raiz.izquierdo

        # Conservamos el orden de búsqueda al trasladar el intermedio.
        nueva_raiz.izquierdo = nodo
        nodo.derecho = intermedio

        # El nodo que baja debe actualizarse antes que el que sube.
        self._actualizar_altura(nodo)
        self._actualizar_altura(nueva_raiz)

        return nueva_raiz

    def _reequilibrar(self, nodo: NodoAVL) -> NodoAVL:
        # Suponemos que los hijos ya tienen alturas correctas
        # y sus subárboles están equilibrados.
        self._actualizar_altura(nodo)
        balance = self._factor_balance(nodo)

        if balance > 1:
            # Con exceso de altura a la izquierda, este hijo debe existir.
            izquierdo = nodo.izquierdo
            assert izquierdo is not None

            # Caso LR: primero transformamos el zigzag en un caso LL.
            if self._factor_balance(izquierdo) < 0:
                nodo.izquierdo = self._rotar_izquierda(izquierdo)

            # Caso LL, o LR ya convertido: sube el hijo izquierdo.
            return self._rotar_derecha(nodo)

        if balance < -1:
            derecho = nodo.derecho
            assert derecho is not None

            # Caso RL: primero transformamos el zigzag en un caso RR.
            if self._factor_balance(derecho) > 0:
                nodo.derecho = self._rotar_derecha(derecho)

            # Caso RR, o RL ya convertido: sube el hijo derecho.
            return self._rotar_izquierda(nodo)

        # Si ya estaba equilibrado, conservamos la raíz actual.
        return nodo
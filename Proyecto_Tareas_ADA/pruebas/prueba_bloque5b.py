from datetime import date
from gestor_tareas.tarea import Tarea
from gestor_tareas.arbol_avl import ArbolAVL, NodoAVL


def crear_nodo(identificador: int) -> NodoAVL:
    # Los datos de urgencia no intervienen en las rotaciones.
    return NodoAVL(
        Tarea(identificador, f"Tarea {identificador}",
              "media", date(2026, 12, 20))
    )


def construir_caso(caso: str):
    # Nodos nuevos para cada prueba: una rotación modifica sus enlaces.
    nodos = {i: crear_nodo(i) for i in (10, 20, 30)}

    # Describimos cada forma como raíz → hijo → nieto.
    formas = {
        "LL": (30, "izquierdo", 20, "izquierdo", 10),
        "RR": (10, "derecho", 20, "derecho", 30),
        "LR": (30, "izquierdo", 10, "derecho", 20),
        "RL": (10, "derecho", 30, "izquierdo", 20),
    }
    raiz, lado, hijo, segundo_lado, nieto = formas[caso]

    # setattr(objeto, nombre, valor) asigna el atributo indicado.
    # Aquí evita repetir cuatro construcciones casi iguales.
    setattr(nodos[raiz], lado, nodos[hijo])
    setattr(nodos[hijo], segundo_lado, nodos[nieto])

    arbol = ArbolAVL()
    arbol._raiz = nodos[raiz]

    # El hijo debe tener su altura correcta antes de reparar la raíz.
    arbol._actualizar_altura(nodos[hijo])
    return arbol, nodos

def prueba_cuatro_casos():
    for caso in ("LL", "RR", "LR", "RL"):
        arbol, nodos = construir_caso(caso)

        # Guardamos la raíz devuelta: la antigua raíz puede haber bajado.
        arbol._raiz = arbol._reequilibrar(arbol._raiz)
        raiz = arbol._raiz

        # Las cuatro formas deben producir el mismo árbol equilibrado.
        assert raiz is nodos[20], caso
        assert raiz.izquierdo is nodos[10], caso
        assert raiz.derecho is nodos[30], caso

        # Comprobamos alturas esperadas, no solo el aspecto del árbol.
        assert raiz.altura == 2, caso
        assert raiz.izquierdo.altura == 1, caso
        assert raiz.derecho.altura == 1, caso

        # Las tareas siguen siendo los objetos originales.
        for identificador, nodo in nodos.items():
            assert arbol.buscar(identificador) is nodo.tarea, caso
            assert arbol._factor_balance(nodo) == 0, caso

def prueba_conservar_intermedio():
    arbol = ArbolAVL()
    nodo_30 = crear_nodo(30)
    nodo_20 = crear_nodo(20)
    nodo_25 = crear_nodo(25)

    nodo_30.izquierdo = nodo_20
    nodo_20.derecho = nodo_25
    arbol._actualizar_altura(nodo_20)
    arbol._actualizar_altura(nodo_30)

    # Probamos directamente el traslado del subárbol intermedio.
    raiz = arbol._rotar_derecha(nodo_30)
    assert raiz is nodo_20
    assert raiz.derecho is nodo_30
    assert nodo_30.izquierdo is nodo_25

    # La rotación inversa también debe conservarlo.
    raiz = arbol._rotar_izquierda(raiz)
    assert raiz is nodo_30
    assert raiz.izquierdo is nodo_20
    assert nodo_20.derecho is nodo_25

if __name__ == "__main__":
    prueba_cuatro_casos()
    prueba_conservar_intermedio()
    print("Bloque 5B: todas las pruebas pasaron")
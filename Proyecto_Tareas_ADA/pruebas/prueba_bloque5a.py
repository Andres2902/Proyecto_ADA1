from datetime import date
from gestor_tareas.tarea import Tarea
from gestor_tareas.arbol_avl import ArbolAVL, NodoAVL


def crear_nodo(identificador: int) -> NodoAVL:
    # Mantenemos iguales prioridad y fecha: aquí solo importa la forma del árbol.
    tarea = Tarea(
        identificador,
        f"Tarea {identificador}",
        "media",
        date(2026, 12, 20),
    )
    return NodoAVL(tarea)

def prueba_alturas_y_balance():
    arbol = ArbolAVL()

    # Caso base: un enlace vacío tiene altura cero.
    assert arbol._altura(None) == 0

    nodo_10 = crear_nodo(10)
    nodo_20 = crear_nodo(20)
    nodo_30 = crear_nodo(30)

    # Una hoja empieza con altura uno y ambos lados vacíos.
    assert arbol._altura(nodo_10) == 1
    assert arbol._factor_balance(nodo_10) == 0

    # Construimos la cadena izquierda: 30 → 20 → 10.
    nodo_30.izquierdo = nodo_20
    nodo_20.izquierdo = nodo_10

    # Actualizamos primero el hijo y después su padre.
    arbol._actualizar_altura(nodo_20)
    arbol._actualizar_altura(nodo_30)

    assert nodo_20.altura == 2
    assert nodo_30.altura == 3
    assert arbol._factor_balance(nodo_20) == 1
    assert arbol._factor_balance(nodo_30) == 2

    # Construimos un ejemplo independiente inclinado a la derecha.
    raiz_derecha = crear_nodo(10)
    raiz_derecha.derecho = crear_nodo(20)
    raiz_derecha.derecho.derecho = crear_nodo(30)

    arbol._actualizar_altura(raiz_derecha.derecho)
    arbol._actualizar_altura(raiz_derecha)

    assert raiz_derecha.altura == 3
    assert arbol._factor_balance(raiz_derecha) == -2

if __name__ == "__main__":
    prueba_alturas_y_balance()
    print("Bloque 5A: todas las pruebas pasaron")
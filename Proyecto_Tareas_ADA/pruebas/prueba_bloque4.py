from datetime import date
from gestor_tareas.tarea import Tarea
from gestor_tareas.arbol_avl import ArbolAVL, NodoAVL


def prueba_busqueda():
    arbol = ArbolAVL()

    # El árbol vacío debe responder sin intentar acceder a una tarea.
    assert arbol.buscar(20) is None

    # Las prioridades no siguen el orden de los ids:
    # esto ayuda a comprobar que buscamos por id, no por urgencia.
    tarea_20 = Tarea(20, "Informe", "baja", date(2026, 12, 20))
    tarea_10 = Tarea(10, "Estudiar", "alta", date(2026, 12, 15))
    tarea_30 = Tarea(30, "Repasar", "media", date(2026, 12, 18))

    # Armamos el árbol a mano SOLO para probar la búsqueda.
    # La inserción automática se implementará en el Bloque 5.
    arbol._raiz = NodoAVL(
        tarea=tarea_20,
        izquierdo=NodoAVL(tarea_10),
        derecho=NodoAVL(tarea_30),
        altura=2,
    )

    # "is" exige identidad: no basta con devolver una copia equivalente.
    assert arbol.buscar(20) is tarea_20
    assert arbol.buscar(10) is tarea_10
    assert arbol.buscar(30) is tarea_30

    # Recorremos rutas que terminan en enlaces vacíos.
    assert arbol.buscar(25) is None
    assert arbol.buscar(5) is None
    assert arbol.buscar(40) is None


# Mantiene el mismo modo de ejecución que tus pruebas anteriores.
if __name__ == "__main__":
    prueba_busqueda()
    print("Bloque 4: todas las pruebas pasaron")
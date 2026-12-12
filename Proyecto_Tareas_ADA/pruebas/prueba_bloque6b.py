import random
from gestor_tareas.arbol_avl import ArbolAVL
from pruebas.prueba_bloque5c import crear_tarea, verificar_avl


def prueba_rotaciones_tras_eliminar():
    # Cada tupla es (inserciones, id_a_eliminar, nueva_raiz_esperada)
    escenarios = (
        ((30, 20, 40, 10), 40, 20),      # Desequilibrio LL -> rotación derecha
        ((10, 5, 20, 30), 5, 20),        # Desequilibrio RR -> rotación izquierda
        ((30, 10, 40, 20), 40, 20),      # Desequilibrio LR -> rotación doble
        ((10, 5, 30, 20), 5, 20),        # Desequilibrio RL -> rotación doble
    )

    for inserciones, id_borrar, nueva_raiz in escenarios:
        arbol = ArbolAVL()
        tareas = {i: crear_tarea(i) for i in inserciones}
        for i in inserciones:
            arbol.insertar(tareas[i])

        eliminada = arbol.eliminar(id_borrar)
        assert eliminada is tareas[id_borrar]
        assert arbol._raiz is not None
        assert arbol._raiz.tarea.id == nueva_raiz
        verificar_avl(arbol._raiz)

        for i, tarea in tareas.items():
            if i != id_borrar:
                assert arbol.buscar(i) is tarea


def prueba_vaciar_arbol_aleatoriamente():
    random.seed(99)
    arbol = ArbolAVL()
    ids = list(range(1, 151))
    random.shuffle(ids)
    tareas = {i: crear_tarea(i) for i in ids}

    for i in ids:
        arbol.insertar(tareas[i])
        verificar_avl(arbol._raiz)

    random.shuffle(ids)
    for restantes_idx, i in enumerate(ids):
        eliminada = arbol.eliminar(i)
        assert eliminada is tareas[i]
        assert arbol.buscar(i) is None
        verificar_avl(arbol._raiz)

    assert arbol._raiz is None


if __name__ == "__main__":
    prueba_rotaciones_tras_eliminar()
    prueba_vaciar_arbol_aleatoriamente()
    print("Bloque 6B: todas las pruebas pasaron")

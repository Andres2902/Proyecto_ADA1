from gestor_tareas.arbol_avl import ArbolAVL
from pruebas.prueba_bloque5c import crear_tarea, verificar_avl


def prueba_casos_de_eliminacion():
    casos = (
        ((20, 10, 30), 10),          # Hoja.
        ((20, 10, 30, 25), 30),      # Un hijo izquierdo.
        ((20, 10, 30, 35), 30),      # Un hijo derecho.
        ((20, 10, 30, 25), 20),      # Dos hijos y sucesor no inmediato.
        ((20, 10, 30), 20),          # Dos hijos y sucesor inmediato.
        ((20,), 20),                 # Único nodo: el árbol queda vacío.
    )

    for identificadores, id_eliminar in casos:
        arbol = ArbolAVL()
        tareas = {i: crear_tarea(i) for i in identificadores}

        for tarea in tareas.values():
            arbol.insertar(tarea)

        eliminada = arbol.eliminar(id_eliminar)

        # Debemos recibir exactamente la tarea que pedimos eliminar.
        assert eliminada is tareas[id_eliminar]
        assert arbol.buscar(id_eliminar) is None

        # Revisamos orden, alturas y equilibrio con el verificador independiente.
        verificar_avl(arbol._raiz)

        # Las tareas restantes deben conservar su identidad.
        for identificador, tarea in tareas.items():
            if identificador != id_eliminar:
                assert arbol.buscar(identificador) is tarea

        if len(tareas) == 1:
            assert arbol._raiz is None


def prueba_id_inexistente():
    arbol = ArbolAVL()

    # Primero lo probamos vacío y después con una tarea.
    for con_tarea in (False, True):
        if con_tarea:
            tarea = crear_tarea(10)
            arbol.insertar(tarea)

        raiz_anterior = arbol._raiz

        try:
            arbol.eliminar(999)
        except ValueError:
            pass  # Resultado esperado según nuestro contrato.
        else:
            raise AssertionError("Se aceptó eliminar un id inexistente")

        # Una operación rechazada no debe cambiar la raíz ni el árbol.
        assert arbol._raiz is raiz_anterior
        verificar_avl(arbol._raiz)

        if con_tarea:
            assert arbol.buscar(10) is tarea


if __name__ == "__main__":
    prueba_casos_de_eliminacion()
    prueba_id_inexistente()
    print("Bloque 6A: todas las pruebas pasaron")

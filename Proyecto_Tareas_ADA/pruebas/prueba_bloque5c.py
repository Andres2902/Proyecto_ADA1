from datetime import date
from gestor_tareas.tarea import Tarea
from gestor_tareas.arbol_avl import ArbolAVL


def crear_tarea(identificador: int) -> Tarea:
    # La inserción se decide por id; los demás campos no afectan su posición.
    return Tarea(
        identificador,
        f"Tarea {identificador}",
        "media",
        date(2026, 12, 20),
    )


def verificar_avl(nodo, minimo=None, maximo=None) -> int:
    # La altura real de un enlace vacío es cero.
    if nodo is None:
        return 0

    # Los límites vienen de TODOS los antepasados, no solo del padre.
    # Esto detecta nodos mal ubicados en cualquier profundidad.
    if minimo is not None:
        assert minimo < nodo.tarea.id
    if maximo is not None:
        assert nodo.tarea.id < maximo

    altura_izquierda = verificar_avl(
        nodo.izquierdo, minimo, nodo.tarea.id
    )
    altura_derecha = verificar_avl(
        nodo.derecho, nodo.tarea.id, maximo
    )

    # Calculamos la altura real independientemente del código del árbol.
    altura_real = 1 + max(altura_izquierda, altura_derecha)
    assert nodo.altura == altura_real
    assert abs(altura_izquierda - altura_derecha) <= 1

    return altura_real

def prueba_inserciones_y_rotaciones():
    secuencias = (
        (30, 20, 10),  # LL
        (10, 20, 30),  # RR
        (30, 10, 20),  # LR
        (10, 30, 20),  # RL
    )

    for secuencia in secuencias:
        arbol = ArbolAVL()
        assert arbol.buscar(20) is None

        tareas = [crear_tarea(i) for i in secuencia]

        for tarea in tareas:
            arbol.insertar(tarea)

            # Verificamos después de CADA inserción, no solo al final.
            verificar_avl(arbol._raiz)

        # Las cuatro secuencias deben terminar con 20 como raíz.
        assert arbol._raiz.tarea.id == 20

        # Insertar y rotar no deben copiar ni perder las tareas.
        for tarea in tareas:
            assert arbol.buscar(tarea.id) is tarea

def prueba_secuencia_larga_y_duplicado():
    arbol = ArbolAVL()
    tareas = [crear_tarea(i) for i in range(1, 31)]

    # Un árbol de búsqueda sin equilibrio se convertiría en una cadena.
    for tarea in tareas:
        arbol.insertar(tarea)
        verificar_avl(arbol._raiz)

    # Usamos un objeto nuevo con un id existente:
    # debemos rechazar el id, no solamente la repetición del mismo objeto.
    duplicada = crear_tarea(15)

    try:
        arbol.insertar(duplicada)
    except ValueError:
        pass  # Resultado esperado: no se aceptan ids duplicados.
    else:
        raise AssertionError("Se aceptó un id duplicado")

    # La inserción rechazada no debe reemplazar ni perder tareas existentes.
    verificar_avl(arbol._raiz)
    for tarea in tareas:
        assert arbol.buscar(tarea.id) is tarea

    assert arbol.buscar(999) is None

if __name__ == "__main__":
    prueba_inserciones_y_rotaciones()
    prueba_secuencia_larga_y_duplicado()
    print("Bloque 5C: todas las pruebas pasaron")
import random
from datetime import date

from gestor_tareas.tarea import Tarea
from gestor_tareas.monticulo import MonticuloDePrioridad


def crear_tarea(id, prioridad, dia=1):
    return Tarea(id, f"Tarea {id}", prioridad, date(2026, 12, dia))


def debe_fallar(operacion):
    try:
        operacion()
    except ValueError:
        return True
    return False


def prueba_posiciones_tras_insertar_y_extraer():
    m = MonticuloDePrioridad()
    tareas = [crear_tarea(i, p) for i, p in [(1, "baja"), (2, "media"), (3, "alta"), (4, "media")]]
    for t in tareas:
        m.insertar(t)
        assert m._es_valido()                       # incluye comprobar las posiciones
    sacada = m.extraer_mas_urgente()
    assert sacada.posicion_en_monticulo == -1       # al salir queda marcada como "fuera"
    assert m._es_valido()


def prueba_eliminar_con_subida():
    # El ejemplo de la teoría: eliminar el 11 obliga a SUBIR el 4.
    m = MonticuloDePrioridad()
    dias = (1, 10, 2, 11, 12, 3, 4)
    tareas = {d: crear_tarea(d, "alta", d) for d in dias}   # id = día, misma prioridad
    for d in dias:
        m.insertar(tareas[d])
    assert [t.id for t in m._elementos] == [1, 10, 2, 11, 12, 3, 4]

    m.eliminar(tareas[11])
    assert [t.id for t in m._elementos] == [1, 4, 2, 10, 12, 3]
    assert m._es_valido()


def prueba_casos_borde():
    # Único elemento
    m = MonticuloDePrioridad()
    unica = crear_tarea(1, "alta")
    m.insertar(unica)
    m.eliminar(unica)
    assert m.esta_vacio() and unica.posicion_en_monticulo == -1

    # Eliminar la raíz equivale a extraer
    m = MonticuloDePrioridad()
    a, b, c = crear_tarea(1, "alta"), crear_tarea(2, "media"), crear_tarea(3, "baja")
    for t in (a, b, c):
        m.insertar(t)
    m.eliminar(a)
    assert m._es_valido() and m.ver_mas_urgente() is b

    # Eliminar el ÚLTIMO elemento del arreglo (el caso borde del "if")
    ultima = m._elementos[-1]
    m.eliminar(ultima)
    assert m._es_valido() and len(m) == 1


def prueba_errores():
    m = MonticuloDePrioridad()
    t = crear_tarea(1, "alta")
    assert debe_fallar(lambda: m.eliminar(t))       # nunca insertada
    m.insertar(t)
    assert debe_fallar(lambda: m.insertar(t))       # duplicada
    m.eliminar(t)
    assert debe_fallar(lambda: m.eliminar(t))       # ya eliminada
    m.insertar(t)                                   # reinsertar es válido
    assert m._es_valido() and len(m) == 1


def prueba_eliminaciones_aleatorias_por_id():
    random.seed(21)
    ids = list(range(1, 301))
    random.shuffle(ids)
    tareas = [
        crear_tarea(i, random.choice(["alta", "media", "baja"]), random.randint(1, 28))
        for i in ids
    ]
    # Este diccionario hace de AVL "de mentira": en el proyecto real,
    # el AVL será quien encuentre la Tarea a partir de su id.
    indice = {t.id: t for t in tareas}

    m = MonticuloDePrioridad()
    for t in tareas:
        m.insertar(t)

    restantes = set(ids)
    for id_ in random.sample(ids, 120):
        m.eliminar(indice[id_])
        restantes.discard(id_)
        assert m._es_valido()                       # tras CADA eliminación
        assert len(m) == len(restantes)

    esperado = [t.id for t in sorted((indice[i] for i in restantes),
                                     key=lambda t: t.clave_de_orden())]
    obtenido = []
    while not m.esta_vacio():
        obtenido.append(m.extraer_mas_urgente().id)
    assert obtenido == esperado                     # las eliminadas no reaparecen


if __name__ == "__main__":
    prueba_posiciones_tras_insertar_y_extraer()
    prueba_eliminar_con_subida()
    prueba_casos_borde()
    prueba_errores()
    prueba_eliminaciones_aleatorias_por_id()
    print("Bloque 3: todas las pruebas pasaron")
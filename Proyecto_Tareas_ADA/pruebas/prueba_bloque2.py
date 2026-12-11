import random
from datetime import date

from gestor_tareas.tarea import Tarea
from gestor_tareas.monticulo import MonticuloDePrioridad


def crear_tarea(id, prioridad, dia=1):
    return Tarea(id, f"Tarea {id}", prioridad, date(2026, 12, dia))


def prueba_monticulo_vacio():
    m = MonticuloDePrioridad()
    assert len(m) == 0 and m.esta_vacio()
    for operacion in (m.extraer_mas_urgente, m.ver_mas_urgente):
        try:
            operacion()
        except IndexError:
            continue
        assert False, "Debió lanzar IndexError con el montículo vacío"


def prueba_ejemplo_del_enunciado():
    m = MonticuloDePrioridad()
    # Se insertan en el orden PEOR (de menos a más urgente): cada una sube hasta la raíz.
    m.insertar(crear_tarea(103, "baja"))
    m.insertar(crear_tarea(102, "media"))
    m.insertar(crear_tarea(101, "alta"))
    assert m.ver_mas_urgente().id == 101
    assert len(m) == 3                        # ver NO extrae
    ids = [m.extraer_mas_urgente().id for _ in range(3)]
    assert ids == [101, 102, 103]


def prueba_validador_detecta_errores():
    # Una "prueba de la prueba": si _es_valido no detectara un heap roto,
    # todas las demás pruebas serían inútiles.
    m = MonticuloDePrioridad()
    m.insertar(crear_tarea(1, "media"))
    m.insertar(crear_tarea(2, "baja"))
    m._elementos[1] = crear_tarea(3, "alta")   # hijo más urgente que su padre
    assert not m._es_valido()


def prueba_orden_de_extraccion_aleatorio():
    random.seed(7)                             # semilla fija: el test es reproducible
    ids = list(range(1, 201))
    random.shuffle(ids)
    tareas = [
        crear_tarea(i, random.choice(["alta", "media", "baja"]), random.randint(1, 28))
        for i in ids
    ]

    m = MonticuloDePrioridad()
    for t in tareas:
        m.insertar(t)
        assert m._es_valido()                  # invariante tras CADA inserción

    # "sorted" se usa solo aquí, como referencia para comprobar el resultado.
    esperado = [t.id for t in sorted(tareas, key=lambda t: t.clave_de_orden())]
    obtenido = []
    while not m.esta_vacio():
        obtenido.append(m.extraer_mas_urgente().id)
        assert m._es_valido()                  # invariante tras CADA extracción
    assert obtenido == esperado


def prueba_operaciones_intercaladas():
    random.seed(11)
    m = MonticuloDePrioridad()
    referencia = []                            # lista simple, buscamos la mejor con min() en O(n)
    siguiente_id = 1
    for _ in range(500):
        if referencia and random.random() < 0.4:
            esperada = min(referencia, key=lambda t: t.clave_de_orden())
            referencia.remove(esperada)
            assert m.extraer_mas_urgente() is esperada
        else:
            t = crear_tarea(siguiente_id, random.choice(["alta", "media", "baja"]), random.randint(1, 28))
            siguiente_id += 1
            m.insertar(t)
            referencia.append(t)
        assert m._es_valido()
        assert len(m) == len(referencia)


if __name__ == "__main__":
    prueba_monticulo_vacio()
    prueba_ejemplo_del_enunciado()
    prueba_validador_detecta_errores()
    prueba_orden_de_extraccion_aleatorio()
    prueba_operaciones_intercaladas()
    print("Bloque 2: todas las pruebas pasaron")
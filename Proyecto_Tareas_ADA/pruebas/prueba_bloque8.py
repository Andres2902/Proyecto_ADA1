from datetime import date
import math
import random
import time

from gestor_tareas.gestor import GestorDeTareas
from pruebas.prueba_bloque5c import verificar_avl


def prueba_1_insercion_prioridades():
    """Caso de prueba 1: ingresar múltiples tareas y verificar orden de extracción."""
    gestor = GestorDeTareas()
    gestor.agregar_tarea(103, "Revisar correos electrónicos", "baja", date(2026, 12, 10))
    gestor.agregar_tarea(102, "Comprar útiles escolares", "media", date(2026, 12, 10))
    gestor.agregar_tarea(101, "Estudiar para el examen", "alta", date(2026, 12, 10))
    gestor.agregar_tarea(104, "Entregar proyecto ADA", "alta", date(2026, 12, 5))

    assert gestor.ver_mas_urgente().id == 104
    orden_extraccion = [gestor.completar_mas_urgente().id for _ in range(4)]
    assert orden_extraccion == [104, 101, 102, 103]
    assert gestor.esta_vacio()


def prueba_2_eliminacion_y_estructura():
    """Caso de prueba 2: extraer y eliminar manteniendo invariantes de Heap y AVL."""
    gestor = GestorDeTareas()
    datos = [
        (10, "T10", "baja", date(2026, 12, 20)),
        (20, "T20", "alta", date(2026, 12, 15)),
        (30, "T30", "media", date(2026, 12, 12)),
        (40, "T40", "alta", date(2026, 12, 10)),
        (50, "T50", "media", date(2026, 12, 18)),
    ]
    for item in datos:
        gestor.agregar_tarea(*item)

    extraida = gestor.completar_mas_urgente()
    assert extraida.id == 40
    assert gestor.buscar_tarea(40) is None
    assert gestor._monticulo._es_valido()
    verificar_avl(gestor._avl._raiz)

    eliminada = gestor.eliminar_tarea(30)
    assert eliminada.id == 30
    assert gestor.buscar_tarea(30) is None
    assert gestor._monticulo._es_valido()
    verificar_avl(gestor._avl._raiz)
    assert len(gestor) == 3


def prueba_3_indexacion_y_tiempos_avl():
    """Caso de prueba 3: buscar elementos aleatorios en el AVL en O(log n)."""
    random.seed(2026)
    gestor = GestorDeTareas()
    total = 2000
    ids = list(range(1, total + 1))
    random.shuffle(ids)

    for i in ids:
        gestor.agregar_tarea(i, f"Tarea {i}", "media", date(2026, 12, 20))

    consultas = random.sample(ids, 200)
    inicio = time.perf_counter()
    for id_buscado in consultas:
        encontrada = gestor.buscar_tarea(id_buscado)
        assert encontrada is not None and encontrada.id == id_buscado
    tiempo_total = time.perf_counter() - inicio

    assert tiempo_total < 0.25


def prueba_4_equilibrio_secuencia_desbalanceada():
    """Caso de prueba 4: insertar secuencia ordenada y confirmar reequilibrio AVL."""
    gestor = GestorDeTareas()
    n = 63
    for i in range(1, n + 1):
        gestor.agregar_tarea(i, f"Tarea secuencial {i}", "alta", date(2026, 12, 15))
        verificar_avl(gestor._avl._raiz)

    altura = gestor.altura_avl()
    cota_avl = math.ceil(1.44 * math.log2(n + 2))
    assert altura <= cota_avl


if __name__ == "__main__":
    prueba_1_insercion_prioridades()
    prueba_2_eliminacion_y_estructura()
    prueba_3_indexacion_y_tiempos_avl()
    prueba_4_equilibrio_secuencia_desbalanceada()
    print("Bloque 8: los 4 casos de prueba exigidos pasaron correctamente")

import random
from datetime import date

from gestor_tareas.gestor import GestorDeTareas
from pruebas.prueba_bloque5c import verificar_avl


def verificar_sincronizacion(gestor: GestorDeTareas) -> None:
    assert gestor._monticulo._es_valido()
    verificar_avl(gestor._avl._raiz)
    por_id = gestor.listar_por_id()
    assert len(por_id) == len(gestor)
    for tarea in por_id:
        assert gestor.buscar_tarea(tarea.id) is tarea
        assert 0 <= tarea.posicion_en_monticulo < len(gestor)
        assert gestor._monticulo._elementos[tarea.posicion_en_monticulo] is tarea


def prueba_ejemplo_del_enunciado():
    gestor = GestorDeTareas()

    t1 = gestor.agregar_tarea(101, "Estudiar para el examen", "alta", date(2026, 12, 15))
    t2 = gestor.agregar_tarea(102, "Comprar útiles escolares", "media", date(2026, 12, 16))
    t3 = gestor.agregar_tarea(103, "Revisar correos electrónicos", "baja", date(2026, 12, 17))
    verificar_sincronizacion(gestor)

    # La tarea más urgente debe ser la 101
    assert gestor.ver_mas_urgente() is t1

    # Búsqueda directa en el AVL por ID
    assert gestor.buscar_tarea(102) is t2
    assert gestor.buscar_tarea(999) is None

    # Completar tarea más urgente la saca de AMBAS estructuras
    completada = gestor.completar_mas_urgente()
    assert completada is t1
    assert completada.posicion_en_monticulo == -1
    assert gestor.buscar_tarea(101) is None
    assert len(gestor) == 2
    assert gestor.ver_mas_urgente() is t2
    verificar_sincronizacion(gestor)

    # Eliminar por ID (103) también sincroniza ambas estructuras
    eliminada = gestor.eliminar_tarea(103)
    assert eliminada is t3
    assert gestor.buscar_tarea(103) is None
    assert len(gestor) == 1
    verificar_sincronizacion(gestor)


def prueba_actualizar_y_duplicados():
    gestor = GestorDeTareas()
    gestor.agregar_tarea(10, "Tarea inicial", "baja", date(2026, 12, 20))
    gestor.agregar_tarea(20, "Tarea media", "media", date(2026, 12, 18))

    # Rechaza ID duplicado sin ensuciar el montículo
    try:
        gestor.agregar_tarea(10, "Duplicada", "alta", date(2026, 12, 10))
        assert False, "Debió rechazar ID duplicado"
    except ValueError:
        pass
    verificar_sincronizacion(gestor)

    # Actualizar prioridad de la 10 a 'alta' la vuelve la más urgente
    gestor.actualizar_tarea(10, nueva_descripcion="Tarea urgente", nueva_prioridad="alta")
    verificar_sincronizacion(gestor)
    assert gestor.ver_mas_urgente().id == 10
    assert gestor.buscar_tarea(10).descripcion == "Tarea urgente"


def prueba_estres_sincronizado():
    random.seed(123)
    gestor = GestorDeTareas()
    ids_activos: list[int] = []

    for i in range(1, 121):
        gestor.agregar_tarea(
            i,
            f"Tarea {i}",
            random.choice(["alta", "media", "baja"]),
            date(2026, 12, random.randint(1, 28)),
        )
        ids_activos.append(i)
        verificar_sincronizacion(gestor)

    for _ in range(50):
        if random.random() < 0.5:
            hecha = gestor.completar_mas_urgente()
            ids_activos.remove(hecha.id)
        else:
            elegido = random.choice(ids_activos)
            borrada = gestor.eliminar_tarea(elegido)
            ids_activos.remove(borrada.id)
        verificar_sincronizacion(gestor)

    assert len(gestor) == len(ids_activos)


if __name__ == "__main__":
    prueba_ejemplo_del_enunciado()
    prueba_actualizar_y_duplicados()
    prueba_estres_sincronizado()
    print("Bloque 7: todas las pruebas pasaron")

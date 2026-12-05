from datetime import date
from gestor_tareas.tarea import Tarea


def debe_fallar(construir):
    """Devuelve True si construir() lanza ValueError."""
    try:
        construir()
    except ValueError:
        return True
    return False


def prueba_creacion_valida():
    t = Tarea(101, "  Estudiar para el examen ", "ALTA", date(2026, 12, 10))
    assert t.prioridad == "alta"                       # se normalizó
    assert t.descripcion == "Estudiar para el examen"  # se limpiaron espacios


def prueba_validaciones():
    f = date(2026, 12, 10)
    assert debe_fallar(lambda: Tarea(1, "x", "urgente", f))   # prioridad inválida
    assert debe_fallar(lambda: Tarea(1, "   ", "alta", f))    # descripción vacía
    assert debe_fallar(lambda: Tarea(1, "x", "alta", "2026-12-10"))  # fecha como texto
    assert debe_fallar(lambda: Tarea("1", "x", "alta", f))    # id no entero


def prueba_orden_de_urgencia():
    a = Tarea(101, "Estudiar", "alta", date(2026, 12, 10))
    b = Tarea(105, "Entregar informe", "alta", date(2026, 12, 5))
    c = Tarea(102, "Comprar útiles", "media", date(2026, 12, 1))
    d = Tarea(103, "Revisar correos", "baja", date(2026, 12, 1))

    assert b.tiene_mas_urgencia_que(a)       # misma prioridad, vence antes
    assert a.tiene_mas_urgencia_que(c)       # alta antes que media (aunque c venza antes)
    assert c.tiene_mas_urgencia_que(d)       # media antes que baja
    assert not a.tiene_mas_urgencia_que(a)   # estricto: no es más urgente que sí misma

    # Desempate por id cuando prioridad y fecha son iguales
    e = Tarea(200, "Otra tarea alta", "alta", date(2026, 12, 10))
    assert a.tiene_mas_urgencia_que(e)       # 101 < 200
    assert not e.tiene_mas_urgencia_que(a)


if __name__ == "__main__":
    prueba_creacion_valida()
    prueba_validaciones()
    prueba_orden_de_urgencia()
    print("Bloque 1: todas las pruebas pasaron")
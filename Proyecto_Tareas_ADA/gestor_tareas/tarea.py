from dataclasses import dataclass, field
from datetime import date


RANGO_PRIORIDAD = {"alta": 0, "media": 1, "baja": 2}

@dataclass
class Tarea:
  
    id: int
    descripcion: str
    prioridad: str  # "alta", "media" o "baja"
    fecha_vencimiento: date
    # Posición actual de esta tarea dentro del montículo (-1 = no está en ninguno).
    #  - init=False: no se pide al crear la tarea; el único que lo escribe es el heap.
    #  - compare=False: dos tareas con los mismos datos siguen siendo "iguales"
    #    aunque estén en posiciones distintas.
    #  - repr=False: no ensucia el print(tarea).
    posicion_en_monticulo: int = field(default=-1, init=False, repr=False, compare=False)

    def __post_init__(self):
        # dataclass llama a __post_init__ justo después de su __init__.
        # Validamos AQUÍ para que sea imposible que exista una Tarea inválida.
        # Si el dato malo nunca entra, ni el heap ni el AVL tienen que
        # defenderse de él en cada operación.
        if not isinstance(self.id, int):
            raise ValueError("El id debe ser un entero")

        if not isinstance(self.descripcion, str) or not self.descripcion.strip():
            raise ValueError("La descripción no puede estar vacía")
        self.descripcion = self.descripcion.strip()

        # Normalizamos ("ALTA ", "Alta" → "alta") porque en la GUI el usuario
        # escribirá o elegirá texto, y no queremos fallar por una mayúscula.
        if (not isinstance(self.prioridad, str)
                or self.prioridad.strip().lower() not in RANGO_PRIORIDAD):
            raise ValueError("La prioridad debe ser 'alta', 'media' o 'baja'")
        self.prioridad = self.prioridad.strip().lower()

        # Exigimos un objeto date (no un texto) porque comparar fechas como
        # objetos es correcto; comparar "5-12-2026" con "10-12-2026" como
        # texto no lo es. La GUI convertirá el texto a date antes de crear la tarea.
        if not isinstance(self.fecha_vencimiento, date):
            raise ValueError("La fecha de vencimiento debe ser un objeto date")

    def clave_de_orden(self) -> tuple[int, date, int]:
        # Tupla de desempate en cascada: (rango, fecha, id).
        #  - rango: separa alta/media/baja.
        #  - fecha: entre tareas del mismo nivel, vence antes = más urgente.
        #  - id:    como es único, garantiza que NUNCA haya dos claves iguales,
        #           así el orden de extracción es siempre determinista.
        return (RANGO_PRIORIDAD[self.prioridad], self.fecha_vencimiento, self.id)

    def tiene_mas_urgencia_que(self, otra: "Tarea") -> bool:
        # Este es el ÚNICO método que el heap usará para comparar. Si algún día
        # cambia el criterio de urgencia, solo se toca aquí y el heap no se entera.
        # Usamos "<" estricto: una tarea no es más urgente que ella misma.
        return self.clave_de_orden() < otra.clave_de_orden()
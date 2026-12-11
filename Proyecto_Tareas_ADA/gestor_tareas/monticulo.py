from gestor_tareas.tarea import Tarea


class MonticuloDePrioridad:
    """Min-heap de tareas: la raíz (índice 0) siempre es la más urgente."""

    def __init__(self):
        # El árbol vive en una lista plana, sin nodos ni punteros. Esto es posible
        # porque el heap es un árbol COMPLETO: la posición de cualquier nodo se
        # calcula con una fórmula.
        # El guion bajo inicial indica "uso interno": nadie de fuera debería
        # tocar esta lista, porque podría romper el invariante del heap.
        self._elementos: list[Tarea] = []

    # Las fórmulas de índices se escriben UNA sola vez, aquí. En el resto del
    # código nunca aparecerá "2*i+1" suelto: si hubiera un error en una fórmula,
    # lo arreglas en un único lugar. Esta es la mejor defensa contra los
    # errores de off-by-one.
    @staticmethod
    def _indice_padre(i: int) -> int:
        return (i - 1) // 2          # lista base 0

    @staticmethod
    def _indice_hijo_izquierdo(i: int) -> int:
        return 2 * i + 1

    @staticmethod
    def _indice_hijo_derecho(i: int) -> int:
        return 2 * i + 2

    def __len__(self) -> int:
        # Con __len__, Python permite escribir len(monticulo).
        return len(self._elementos)

    def esta_vacio(self) -> bool:
        return len(self._elementos) == 0

    def ver_mas_urgente(self) -> Tarea:
        # Consulta la raíz sin sacarla. Es O(1): siempre está en el índice 0.
        if self.esta_vacio():
            raise IndexError("El montículo está vacío")
        return self._elementos[0]

    def _intercambiar(self, i: int, j: int) -> None:
        # TODAS las veces que se mueve una tarea de lugar pasarán por este método.
        # Parece un detalle, pero en el Bloque 3 necesitaremos saber en qué
        # posición está cada tarea, y entonces este será el único método que
        # habrá que modificar. Python permite el intercambio en una línea
        # sin variable temporal.
        self._elementos[i], self._elementos[j] = self._elementos[j], self._elementos[i]

    def _subir(self, i: int) -> None:
        # Repara el invariante hacia ARRIBA: el elemento en la posición i
        # puede ser más urgente que su padre. Mientras lo sea, lo subimos.
        # La condición "i > 0" es esencial: la raíz no tiene padre y ahí
        # se termina.
        while i > 0:
            padre = self._indice_padre(i)
            if self._elementos[i].tiene_mas_urgencia_que(self._elementos[padre]):
                self._intercambiar(i, padre)
                i = padre        # seguimos con el elemento en su nueva posición
            else:
                break            # ya no es más urgente que su padre: invariante restaurado

    def insertar(self, tarea: Tarea) -> None:
        # 1) Agregar al final mantiene la forma completa del árbol: es el
        #    único hueco que no obliga a mover nada más.
        self._elementos.append(tarea)
        # 2) La nueva tarea puede violar el invariante solo con su padre, así
        #    que basta con subirla. Peor caso: llega a la raíz → O(log n).
        self._subir(len(self._elementos) - 1)

    def _bajar(self, i: int) -> None:
        # Repara el invariante hacia ABAJO: el elemento en la posición i puede
        # ser menos urgente que alguno de sus hijos. Mientras lo sea, baja.
        n = len(self._elementos)
        while True:
            izquierdo = self._indice_hijo_izquierdo(i)
            derecho = self._indice_hijo_derecho(i)

            # "candidato" es quién debería ocupar la posición i. Empieza siendo
            # el propio i. Luego se compara con cada hijo (solo si existe:
            # por eso el "< n" va ANTES de acceder a la lista).
            candidato = i
            if izquierdo < n and self._elementos[izquierdo].tiene_mas_urgencia_que(self._elementos[candidato]):
                candidato = izquierdo
            # El derecho se compara contra el candidato ACTUAL (el padre o el
            # izquierdo), no contra el padre. Así al final "candidato" es el
            # más urgente de los TRES, que es exactamente a quien hay que subir.
            if derecho < n and self._elementos[derecho].tiene_mas_urgencia_que(self._elementos[candidato]):
                candidato = derecho

            if candidato == i:
                break            # el elemento ya es más urgente que sus hijos (o no tiene hijos)

            self._intercambiar(i, candidato)
            i = candidato        # seguimos bajando desde su nueva posición

    def extraer_mas_urgente(self) -> Tarea:
        if self.esta_vacio():
            raise IndexError("El montículo está vacío")

        # 1) Llevamos la raíz al final. Si pusiéramos "pop(0)" directamente,
        #    Python tendría que desplazar todos los elementos (O(n)).
        #    Quitar el último, en cambio, es O(1).
        ultimo = len(self._elementos) - 1
        self._intercambiar(0, ultimo)

        # 2) Ahora la tarea más urgente está al final: la sacamos.
        #    IMPORTANTE: se hace ANTES de bajar, para que _bajar no vea
        #    la tarea ya extraída como si siguiera dentro del heap.
        tarea = self._elementos.pop()

        # 3) El elemento que quedó en la raíz no necesariamente pertenece ahí.
        #    Lo bajamos hasta restaurar el invariante. El "if" cubre el caso en
        #    que el heap quedó vacío (había un solo elemento).
        if self._elementos:
            self._bajar(0)

        return tarea

    def _es_valido(self) -> bool:
        # Comprueba el invariante completo: ningún hijo es más urgente que su
        # padre. Cuesta O(n), así que NO se usa en la lógica normal; es una
        # herramienta para pruebas y depuración. Es la forma de comprobar el
        # criterio "se mantiene la estructura tras cada operación".
        for i in range(1, len(self._elementos)):
            padre = self._indice_padre(i)
            if self._elementos[i].tiene_mas_urgencia_que(self._elementos[padre]):
                return False
        return True
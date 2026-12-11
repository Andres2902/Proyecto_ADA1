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
        self._elementos[i], self._elementos[j] = self._elementos[j], self._elementos[i]
        # Tras el intercambio, en la posición i está lo que antes estaba en j
        # (y viceversa). Cada tarea debe anotar su NUEVA posición. Como TODO
        # movimiento del heap pasa por aquí, es imposible olvidarse de sincronizar
        # en subir, bajar, extraer o eliminar: se hace en un único lugar.
        self._elementos[i].posicion_en_monticulo = i
        self._elementos[j].posicion_en_monticulo = j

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
        # Una tarea con posición distinta de -1 ya vive en un montículo.
        # Insertarla de nuevo la duplicaría y las posiciones dejarían de ser
        # confiables. Mejor fallar aquí, de forma visible.
        if tarea.posicion_en_monticulo != -1:
            raise ValueError("La tarea ya está en un montículo")

        self._elementos.append(tarea)
        # append no usa _intercambiar, así que anotamos la posición a mano:
        # el último índice, que es len - 1.
        tarea.posicion_en_monticulo = len(self._elementos) - 1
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

        ultimo = len(self._elementos) - 1
        self._intercambiar(0, ultimo)
        tarea = self._elementos.pop()
        # La tarea ya no pertenece al heap: se marca como "fuera" (-1). Sin esto
        # no podría reinsertarse nunca, y eliminar() la daría por válida.
        tarea.posicion_en_monticulo = -1

        if self._elementos:
            self._bajar(0)

        return tarea

    def _es_valido(self) -> bool:
        for i in range(len(self._elementos)):
            # Invariante nuevo: cada tarea sabe su posición real. Es lo que hace
            # confiable a eliminar(), así que merece vigilancia.
            if self._elementos[i].posicion_en_monticulo != i:
                return False
            # Invariante de siempre: ningún hijo es más urgente que su padre.
            # (La raíz, i = 0, no tiene padre, por eso se salta.)
            if i > 0:
                padre = self._indice_padre(i)
                if self._elementos[i].tiene_mas_urgencia_que(self._elementos[padre]):
                    return False
        return True

    def eliminar(self, tarea: Tarea) -> None:
        posicion = tarea.posicion_en_monticulo

        # Validación en tres capas. La posición guardada es una copia de la
        # verdad, y las copias pueden estar mal (tarea nunca insertada, ya
        # eliminada o de otro montículo). La última condición, "is not", comprueba
        # que en esa posición esté exactamente ESTE objeto, no uno parecido.
        if (posicion < 0
                or posicion >= len(self._elementos)
                or self._elementos[posicion] is not tarea):
            raise ValueError("La tarea no está en este montículo")

        # Mismo truco que en extraer: mover al final lo que queremos quitar,
        # para encoger la lista sin dejar huecos.
        ultimo = len(self._elementos) - 1
        self._intercambiar(posicion, ultimo)
        self._elementos.pop()
        tarea.posicion_en_monticulo = -1

        # CASO BORDE: si la tarea eliminada era la última, no hay nadie que
        # reparar. "posicion" ahora apunta fuera de la lista (posición == len),
        # y acceder ahí daría IndexError.
        if posicion < len(self._elementos):
            # El elemento que llegó a "posicion" viene de otra rama del árbol: puede
            # ser más urgente que su nuevo padre (hay que subir) o menos urgente
            # que sus nuevos hijos (hay que bajar). Probamos ambas: solo una
            # moverá algo, la otra queda quieta sin hacer daño.
            self._subir(posicion)
            self._bajar(posicion) 
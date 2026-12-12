from datetime import date
from typing import Optional

from gestor_tareas.arbol_avl import ArbolAVL, NodoAVL
from gestor_tareas.monticulo import MonticuloDePrioridad
from gestor_tareas.tarea import Tarea


class GestorDeTareas:
    """Coordina el montículo de prioridad y el árbol AVL de forma sincronizada."""

    def __init__(self):
        self._monticulo = MonticuloDePrioridad()
        self._avl = ArbolAVL()

    def __len__(self) -> int:
        return len(self._monticulo)

    def esta_vacio(self) -> bool:
        return self._monticulo.esta_vacio()

    def limpiar(self) -> None:
        self._monticulo = MonticuloDePrioridad()
        self._avl = ArbolAVL()

    def registrar_tarea(self, tarea: Tarea) -> None:
        # Insertamos primero en el AVL: si el id ya existe, lanza ValueError
        # antes de tocar el montículo, evitando estados inconsistentes.
        self._avl.insertar(tarea)
        try:
            self._monticulo.insertar(tarea)
        except Exception:
            self._avl.eliminar(tarea.id)
            raise

    def agregar_tarea(
        self,
        id: int,
        descripcion: str,
        prioridad: str,
        fecha_vencimiento: date,
    ) -> Tarea:
        tarea = Tarea(id, descripcion, prioridad, fecha_vencimiento)
        self.registrar_tarea(tarea)
        return tarea

    def buscar_tarea(self, id_buscado: int) -> Optional[Tarea]:
        # Búsqueda en O(log n) usando el índice AVL.
        return self._avl.buscar(id_buscado)

    def ver_mas_urgente(self) -> Tarea:
        # Consulta O(1) en la raíz del montículo sin extraerla.
        return self._monticulo.ver_mas_urgente()

    def completar_mas_urgente(self) -> Tarea:
        # Extrae la más prioritaria del heap en O(log n) y la borra del AVL en O(log n).
        tarea = self._monticulo.extraer_mas_urgente()
        self._avl.eliminar(tarea.id)
        return tarea

    def eliminar_tarea(self, id_eliminar: int) -> Tarea:
        # Busca y elimina en el AVL en O(log n), luego elimina del heap en O(log n)
        # aprovechando posicion_en_monticulo.
        tarea = self._avl.eliminar(id_eliminar)
        self._monticulo.eliminar(tarea)
        return tarea

    def actualizar_tarea(
        self,
        id_tarea: int,
        nueva_descripcion: Optional[str] = None,
        nueva_prioridad: Optional[str] = None,
        nueva_fecha: Optional[date] = None,
    ) -> Tarea:
        # Para no romper el invariante del heap, extraemos de ambos,
        # creamos la tarea validada con los nuevos datos y la reinsertamos.
        actual = self.buscar_tarea(id_tarea)
        if actual is None:
            raise ValueError(f"No existe una tarea con id {id_tarea}")

        descripcion = (
            nueva_descripcion if nueva_descripcion is not None else actual.descripcion
        )
        prioridad = (
            nueva_prioridad if nueva_prioridad is not None else actual.prioridad
        )
        fecha = (
            nueva_fecha if nueva_fecha is not None else actual.fecha_vencimiento
        )

        # Validamos antes de eliminar la anterior por si algún dato nuevo es inválido.
        actualizada = Tarea(id_tarea, descripcion, prioridad, fecha)

        self.eliminar_tarea(id_tarea)
        self.registrar_tarea(actualizada)
        return actualizada

    def listar_por_id(self) -> list[Tarea]:
        resultado: list[Tarea] = []
        self._recorrer_inorden(self._avl._raiz, resultado)
        return resultado

    def _recorrer_inorden(
        self, nodo: Optional[NodoAVL], acumulador: list[Tarea]
    ) -> None:
        if nodo is None:
            return
        self._recorrer_inorden(nodo.izquierdo, acumulador)
        acumulador.append(nodo.tarea)
        self._recorrer_inorden(nodo.derecho, acumulador)

    def listar_por_urgencia(self) -> list[Tarea]:
        return sorted(self._monticulo._elementos, key=lambda t: t.clave_de_orden())

    def altura_avl(self) -> int:
        return self._avl._altura(self._avl._raiz)

    def representar_avl_texto(self) -> str:
        if self._avl._raiz is None:
            return "(Árbol AVL vacío)"
        lineas: list[str] = []
        self._construir_vista_arbol(self._avl._raiz, "", True, lineas)
        return "\n".join(lineas)

    def _construir_vista_arbol(
        self,
        nodo: Optional[NodoAVL],
        prefijo: str,
        es_ultimo: bool,
        lineas: list[str],
    ) -> None:
        if nodo is None:
            return
        conector = "└── " if es_ultimo else "├── "
        fb = self._avl._factor_balance(nodo)
        lineas.append(
            f"{prefijo}{conector}[ID {nodo.tarea.id}] {nodo.tarea.descripcion} "
            f"({nodo.tarea.prioridad}, h={nodo.altura}, fb={fb:+d})"
        )
        nuevo_prefijo = prefijo + ("    " if es_ultimo else "│   ")
        hijos = [h for h in (nodo.izquierdo, nodo.derecho) if h is not None]
        for idx, hijo in enumerate(hijos):
            self._construir_vista_arbol(
                hijo, nuevo_prefijo, idx == len(hijos) - 1, lineas
            )

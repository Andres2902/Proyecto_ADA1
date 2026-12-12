from datetime import date, timedelta
import time
import tkinter as tk
from tkinter import messagebox, ttk

from gestor_tareas.gestor import GestorDeTareas


class AplicacionGestorTareas:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Gestor de Tareas — Min-Heap + Árbol AVL")
        self.root.geometry("1120x680")
        self.root.minsize(960, 600)

        self.gestor = GestorDeTareas()
        self._configurar_estilos()
        self._construir_interfaz()
        self._refrescar_vistas("Sistema listo. Agrega tareas o carga una demo para probar.")

    def _configurar_estilos(self) -> None:
        style = ttk.Style()
        if "clam" in style.theme_names():
            style.theme_use("clam")

        style.configure("Header.TLabel", font=("Sans", 14, "bold"))
        style.configure("Subheader.TLabel", font=("Sans", 10))
        style.configure("Urgente.TLabel", font=("Sans", 10, "bold"), foreground="#b91c1c")
        style.configure("Section.TLabelframe.Label", font=("Sans", 10, "bold"))
        style.configure("Treeview", rowheight=26, font=("Sans", 9))
        style.configure("Treeview.Heading", font=("Sans", 9, "bold"))

    def _construir_interfaz(self) -> None:
        self.root.columnconfigure(0, weight=0)
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(1, weight=1)

        # --- Encabezado superior ---
        frame_top = ttk.Frame(self.root, padding=(14, 10))
        frame_top.grid(row=0, column=0, columnspan=2, sticky="ew")
        frame_top.columnconfigure(0, weight=1)

        ttk.Label(
            frame_top,
            text="Sistema de Productividad — Cola de Prioridad (Heap) e Indexación AVL",
            style="Header.TLabel",
        ).grid(row=0, column=0, sticky="w")

        self.lbl_urgente = ttk.Label(
            frame_top,
            text="Más urgente: (sin tareas pendientes)",
            style="Urgente.TLabel",
        )
        self.lbl_urgente.grid(row=1, column=0, sticky="w", pady=(4, 0))

        # --- Panel izquierdo: controles ---
        panel_izq = ttk.Frame(self.root, padding=(14, 6))
        panel_izq.grid(row=1, column=0, sticky="ns")

        # 1. Formulario Agregar / Actualizar
        frm_form = ttk.LabelFrame(
            panel_izq,
            text=" 1. Agregar o Actualizar Tarea ",
            padding=10,
            style="Section.TLabelframe",
        )
        frm_form.pack(fill="x", pady=(0, 10))

        ttk.Label(frm_form, text="ID único (entero):").grid(row=0, column=0, sticky="w", pady=3)
        self.ent_id = ttk.Entry(frm_form, width=24)
        self.ent_id.grid(row=0, column=1, sticky="ew", pady=3, padx=(8, 0))

        ttk.Label(frm_form, text="Descripción:").grid(row=1, column=0, sticky="w", pady=3)
        self.ent_desc = ttk.Entry(frm_form, width=24)
        self.ent_desc.grid(row=1, column=1, sticky="ew", pady=3, padx=(8, 0))

        ttk.Label(frm_form, text="Prioridad:").grid(row=2, column=0, sticky="w", pady=3)
        self.cmb_prioridad = ttk.Combobox(
            frm_form,
            values=["alta", "media", "baja"],
            state="readonly",
            width=21,
        )
        self.cmb_prioridad.set("alta")
        self.cmb_prioridad.grid(row=2, column=1, sticky="ew", pady=3, padx=(8, 0))

        ttk.Label(frm_form, text="Vencimiento (YYYY-MM-DD):").grid(row=3, column=0, sticky="w", pady=3)
        self.ent_fecha = ttk.Entry(frm_form, width=24)
        self.ent_fecha.insert(0, (date.today() + timedelta(days=3)).isoformat())
        self.ent_fecha.grid(row=3, column=1, sticky="ew", pady=3, padx=(8, 0))

        frm_btns_form = ttk.Frame(frm_form)
        frm_btns_form.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        frm_btns_form.columnconfigure(0, weight=1)
        frm_btns_form.columnconfigure(1, weight=1)

        ttk.Button(
            frm_btns_form, text="Agregar Tarea", command=self._accion_agregar
        ).grid(row=0, column=0, sticky="ew", padx=(0, 4))

        ttk.Button(
            frm_btns_form, text="Actualizar por ID", command=self._accion_actualizar
        ).grid(row=0, column=1, sticky="ew", padx=(4, 0))

        # 2. Operaciones sobre Heap y AVL
        frm_ops = ttk.LabelFrame(
            panel_izq,
            text=" 2. Operaciones Heap / AVL ",
            padding=10,
            style="Section.TLabelframe",
        )
        frm_ops.pack(fill="x", pady=(0, 10))

        ttk.Button(
            frm_ops,
            text="Completar Tarea Más Urgente (Extraer Heap)",
            command=self._accion_completar_urgente,
        ).pack(fill="x", pady=(0, 8))

        frm_id_op = ttk.Frame(frm_ops)
        frm_id_op.pack(fill="x")
        ttk.Label(frm_id_op, text="ID:").pack(side="left")
        self.ent_id_op = ttk.Entry(frm_id_op, width=10)
        self.ent_id_op.pack(side="left", padx=6)

        ttk.Button(
            frm_id_op, text="Buscar (AVL)", command=self._accion_buscar
        ).pack(side="left", expand=True, fill="x", padx=(0, 4))

        ttk.Button(
            frm_id_op, text="Eliminar", command=self._accion_eliminar_id
        ).pack(side="left", expand=True, fill="x")

        # 3. Demos rápidas para casos de prueba
        frm_demos = ttk.LabelFrame(
            panel_izq,
            text=" 3. Casos de Prueba Rápidos ",
            padding=10,
            style="Section.TLabelframe",
        )
        frm_demos.pack(fill="x")

        ttk.Button(
            frm_demos,
            text="Cargar Ejemplo del Enunciado (101, 102, 103)",
            command=self._demo_enunciado,
        ).pack(fill="x", pady=(0, 5))

        ttk.Button(
            frm_demos,
            text="Demo Equilibrio AVL (IDs 1..15 seguidos)",
            command=self._demo_equilibrio,
        ).pack(fill="x", pady=(0, 5))

        ttk.Button(
            frm_demos,
            text="Limpiar Todas las Tareas",
            command=self._accion_limpiar,
        ).pack(fill="x")

        # --- Panel derecho: vistas sincronizadas ---
        panel_der = ttk.Frame(self.root, padding=(6, 6, 14, 6))
        panel_der.grid(row=1, column=1, sticky="nsew")
        panel_der.columnconfigure(0, weight=1)
        panel_der.rowconfigure(0, weight=1)

        notebook = ttk.Notebook(panel_der)
        notebook.grid(row=0, column=0, sticky="nsew")

        # Pestaña 1: Montículo (Cola de prioridad)
        tab_heap = ttk.Frame(notebook, padding=8)
        tab_heap.columnconfigure(0, weight=1)
        tab_heap.rowconfigure(1, weight=1)
        notebook.add(tab_heap, text="Cola de Prioridad (Min-Heap)")

        ttk.Label(
            tab_heap,
            text="Orden de atención según urgencia: (prioridad, fecha de vencimiento, id). La fila 0 es la raíz del montículo.",
            style="Subheader.TLabel",
        ).grid(row=0, column=0, sticky="w", pady=(0, 6))

        cols_heap = ("pos", "id", "prioridad", "fecha", "descripcion")
        self.tree_heap = ttk.Treeview(tab_heap, columns=cols_heap, show="headings")
        self.tree_heap.heading("pos", text="Pos. Heap")
        self.tree_heap.heading("id", text="ID")
        self.tree_heap.heading("prioridad", text="Prioridad")
        self.tree_heap.heading("fecha", text="Vencimiento")
        self.tree_heap.heading("descripcion", text="Descripción")
        self.tree_heap.column("pos", width=75, anchor="center")
        self.tree_heap.column("id", width=65, anchor="center")
        self.tree_heap.column("prioridad", width=85, anchor="center")
        self.tree_heap.column("fecha", width=105, anchor="center")
        self.tree_heap.column("descripcion", width=310, anchor="w")
        self.tree_heap.tag_configure("top", background="#fee2e2")
        self.tree_heap.grid(row=1, column=0, sticky="nsew")

        # Pestaña 2: Índice AVL ordenado por ID
        tab_avl_lista = ttk.Frame(notebook, padding=8)
        tab_avl_lista.columnconfigure(0, weight=1)
        tab_avl_lista.rowconfigure(1, weight=1)
        notebook.add(tab_avl_lista, text="Índice AVL (Ordenado por ID)")

        ttk.Label(
            tab_avl_lista,
            text="Recorrido inorden del árbol AVL: permite búsqueda y eliminación por ID en tiempo O(log n).",
            style="Subheader.TLabel",
        ).grid(row=0, column=0, sticky="w", pady=(0, 6))

        cols_avl = ("id", "descripcion", "prioridad", "fecha", "pos_heap")
        self.tree_avl = ttk.Treeview(tab_avl_lista, columns=cols_avl, show="headings")
        self.tree_avl.heading("id", text="ID")
        self.tree_avl.heading("descripcion", text="Descripción")
        self.tree_avl.heading("prioridad", text="Prioridad")
        self.tree_avl.heading("fecha", text="Vencimiento")
        self.tree_avl.heading("pos_heap", text="Índ. en Heap")
        self.tree_avl.column("id", width=65, anchor="center")
        self.tree_avl.column("descripcion", width=310, anchor="w")
        self.tree_avl.column("prioridad", width=85, anchor="center")
        self.tree_avl.column("fecha", width=105, anchor="center")
        self.tree_avl.column("pos_heap", width=90, anchor="center")
        self.tree_avl.grid(row=1, column=0, sticky="nsew")

        # Pestaña 3: Estructura visual y balance del Árbol AVL
        tab_avl_tree = ttk.Frame(notebook, padding=8)
        tab_avl_tree.columnconfigure(0, weight=1)
        tab_avl_tree.rowconfigure(1, weight=1)
        notebook.add(tab_avl_tree, text="Estructura y Balance AVL")

        self.lbl_metricas_avl = ttk.Label(
            tab_avl_tree,
            text="Total tareas: 0 | Altura AVL: 0",
            style="Subheader.TLabel",
        )
        self.lbl_metricas_avl.grid(row=0, column=0, sticky="w", pady=(0, 6))

        self.txt_arbol = tk.Text(
            tab_avl_tree,
            font=("Monospace", 10),
            wrap="none",
            state="disabled",
            bg="#f8fafc",
            relief="solid",
            borderwidth=1,
        )
        self.txt_arbol.grid(row=1, column=0, sticky="nsew")

        # --- Barra de estado inferior ---
        self.lbl_estado = ttk.Label(
            self.root,
            text="",
            relief="sunken",
            anchor="w",
            padding=(12, 5),
        )
        self.lbl_estado.grid(row=2, column=0, columnspan=2, sticky="ew")

    def _leer_formulario(self) -> tuple[int, str, str, date]:
        texto_id = self.ent_id.get().strip()
        if not texto_id:
            raise ValueError("Ingresa un ID numérico.")
        try:
            id_tarea = int(texto_id)
        except ValueError as exc:
            raise ValueError("El ID debe ser un número entero.") from exc

        descripcion = self.ent_desc.get().strip()
        prioridad = self.cmb_prioridad.get().strip()
        texto_fecha = self.ent_fecha.get().strip()
        try:
            fecha = date.fromisoformat(texto_fecha)
        except ValueError as exc:
            raise ValueError("La fecha debe tener formato YYYY-MM-DD (ej. 2026-12-20).") from exc

        return id_tarea, descripcion, prioridad, fecha

    def _accion_agregar(self) -> None:
        try:
            id_tarea, descripcion, prioridad, fecha = self._leer_formulario()
            tarea = self.gestor.agregar_tarea(id_tarea, descripcion, prioridad, fecha)
            self.ent_id.delete(0, tk.END)
            self.ent_desc.delete(0, tk.END)
            self._refrescar_vistas(
                f"Agregada tarea ID {tarea.id} ('{tarea.descripcion}') al Heap y al Árbol AVL."
            )
        except ValueError as err:
            messagebox.showerror("Error al agregar", str(err))

    def _accion_actualizar(self) -> None:
        try:
            id_tarea, descripcion, prioridad, fecha = self._leer_formulario()
            tarea = self.gestor.actualizar_tarea(
                id_tarea,
                nueva_descripcion=descripcion,
                nueva_prioridad=prioridad,
                nueva_fecha=fecha,
            )
            self._refrescar_vistas(
                f"Actualizada tarea ID {tarea.id}: prioridad '{tarea.prioridad}', vence {tarea.fecha_vencimiento}."
            )
        except ValueError as err:
            messagebox.showerror("Error al actualizar", str(err))

    def _accion_completar_urgente(self) -> None:
        if self.gestor.esta_vacio():
            messagebox.showinfo("Sin tareas", "No hay tareas pendientes en el montículo.")
            return
        tarea = self.gestor.completar_mas_urgente()
        self._refrescar_vistas(
            f"Completada y eliminada de ambas estructuras: [ID {tarea.id}] {tarea.descripcion}."
        )

    def _leer_id_operacion(self) -> int:
        texto = self.ent_id_op.get().strip()
        if not texto:
            raise ValueError("Escribe el ID en el campo de operación.")
        try:
            return int(texto)
        except ValueError as exc:
            raise ValueError("El ID a consultar/eliminar debe ser entero.") from exc

    def _accion_buscar(self) -> None:
        try:
            id_buscado = self._leer_id_operacion()
            inicio = time.perf_counter()
            tarea = self.gestor.buscar_tarea(id_buscado)
            duracion_us = (time.perf_counter() - inicio) * 1_000_000

            if tarea is None:
                self._refrescar_vistas(
                    f"Búsqueda AVL: no existe tarea con ID {id_buscado} ({duracion_us:.2f} µs)."
                )
                messagebox.showinfo("No encontrada", f"No hay ninguna tarea con ID {id_buscado}.")
            else:
                self._refrescar_vistas(
                    f"Encontrada en AVL en {duracion_us:.2f} µs -> [ID {tarea.id}] "
                    f"{tarea.descripcion} (prioridad: {tarea.prioridad}, vence: {tarea.fecha_vencimiento})."
                )
                messagebox.showinfo(
                    "Tarea encontrada (Árbol AVL)",
                    f"ID: {tarea.id}\n"
                    f"Descripción: {tarea.descripcion}\n"
                    f"Prioridad: {tarea.prioridad}\n"
                    f"Vencimiento: {tarea.fecha_vencimiento}\n"
                    f"Posición en Heap: {tarea.posicion_en_monticulo}\n"
                    f"Tiempo de búsqueda AVL: {duracion_us:.2f} µs",
                )
        except ValueError as err:
            messagebox.showerror("Error de búsqueda", str(err))

    def _accion_eliminar_id(self) -> None:
        try:
            id_borrar = self._leer_id_operacion()
            tarea = self.gestor.eliminar_tarea(id_borrar)
            self.ent_id_op.delete(0, tk.END)
            self._refrescar_vistas(
                f"Eliminada tarea ID {tarea.id} ('{tarea.descripcion}') del AVL y del Heap."
            )
        except ValueError as err:
            messagebox.showerror("Error al eliminar", str(err))

    def _demo_enunciado(self) -> None:
        self.gestor.limpiar()
        self.gestor.agregar_tarea(101, "Estudiar para el examen", "alta", date(2026, 12, 15))
        self.gestor.agregar_tarea(102, "Comprar útiles escolares", "media", date(2026, 12, 16))
        self.gestor.agregar_tarea(103, "Revisar correos electrónicos", "baja", date(2026, 12, 17))
        self._refrescar_vistas(
            "Cargado ejemplo del enunciado (IDs 101, 102, 103). La 101 quedó en la cima del Heap."
        )

    def _demo_equilibrio(self) -> None:
        self.gestor.limpiar()
        prioridades = ["baja", "media", "alta"]
        for i in range(1, 16):
            self.gestor.agregar_tarea(
                i,
                f"Tarea secuencial #{i}",
                prioridades[i % 3],
                date(2026, 12, i),
            )
        self._refrescar_vistas(
            f"Insertados 15 IDs consecutivos (1..15). El AVL se reequilibró solo a altura {self.gestor.altura_avl()}."
        )

    def _accion_limpiar(self) -> None:
        self.gestor.limpiar()
        self._refrescar_vistas("Todas las tareas fueron eliminadas.")

    def _refrescar_vistas(self, mensaje_estado: str) -> None:
        # 1. Banner de tarea más urgente
        if self.gestor.esta_vacio():
            self.lbl_urgente.config(text="Más urgente: (sin tareas pendientes)")
        else:
            top = self.gestor.ver_mas_urgente()
            self.lbl_urgente.config(
                text=f"Más urgente: [ID {top.id}] {top.descripcion} "
                f"(prioridad {top.prioridad.upper()}, vence {top.fecha_vencimiento})"
            )

        # 2. Tabla del montículo (orden de extracción)
        for item in self.tree_heap.get_children():
            self.tree_heap.delete(item)
        for idx, tarea in enumerate(self.gestor.listar_por_urgencia()):
            tags = ("top",) if idx == 0 else ()
            self.tree_heap.insert(
                "",
                "end",
                values=(
                    idx,
                    tarea.id,
                    tarea.prioridad.upper(),
                    tarea.fecha_vencimiento.isoformat(),
                    tarea.descripcion,
                ),
                tags=tags,
            )

        # 3. Tabla del árbol AVL (inorden por ID)
        for item in self.tree_avl.get_children():
            self.tree_avl.delete(item)
        for tarea in self.gestor.listar_por_id():
            self.tree_avl.insert(
                "",
                "end",
                values=(
                    tarea.id,
                    tarea.descripcion,
                    tarea.prioridad.upper(),
                    tarea.fecha_vencimiento.isoformat(),
                    tarea.posicion_en_monticulo,
                ),
            )

        # 4. Vista estructural del árbol AVL
        total = len(self.gestor)
        altura = self.gestor.altura_avl()
        self.lbl_metricas_avl.config(
            text=f"Total tareas indexadas: {total} | Altura actual del AVL: {altura} "
            f"(sin balanceo serían {total} niveles)"
        )

        self.txt_arbol.config(state="normal")
        self.txt_arbol.delete("1.0", tk.END)
        self.txt_arbol.insert("1.0", self.gestor.representar_avl_texto())
        self.txt_arbol.config(state="disabled")

        self.lbl_estado.config(text=mensaje_estado)


def iniciar_app() -> None:
    root = tk.Tk()
    AplicacionGestorTareas(root)
    root.mainloop()


if __name__ == "__main__":
    iniciar_app()

import tkinter as tk
from tkinter import ttk
from servicios.tarea_servicio import TareaServicio

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        self.servicio = TareaServicio()

        # Entrada
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)

        self.entry.bind("<Return>", self.agregar_evento)

        # Botones
        tk.Button(root, text="Añadir", command=self.agregar).pack(pady=5)
        tk.Button(root, text="Completar", command=self.completar).pack(pady=5)
        tk.Button(root, text="Eliminar", command=self.eliminar).pack(pady=5)

        # Lista
        self.lista = tk.Listbox(root, width=50)
        self.lista.pack(pady=10)

        self.lista.bind("<Double-1>", self.completar_evento)

    def agregar(self):
        texto = self.entry.get().strip()
        if texto:
            self.servicio.agregar(texto)
            self.entry.delete(0, tk.END)
            self.actualizar()

    def agregar_evento(self, event):
        self.agregar()

    def completar(self):
        seleccion = self.lista.curselection()
        if seleccion:
            index = seleccion[0]
            tarea = self.servicio.listar()[index]
            self.servicio.completar(tarea.id)
            self.actualizar()

    def completar_evento(self, event):
        self.completar()

    def eliminar(self):
        seleccion = self.lista.curselection()
        if seleccion:
            index = seleccion[0]
            tarea = self.servicio.listar()[index]
            self.servicio.eliminar(tarea.id)
            self.actualizar()SS

    def actualizar(self):
        self.lista.delete(0, tk.END)
        for t in self.servicio.listar():
            texto = t.descripcion
            if t.completada:
                texto = "[✔] " + texto
            self.lista.insert(tk.END, texto)
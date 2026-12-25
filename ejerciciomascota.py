import tkinter as tk
from tkinter import ttk


class Mascota:
    def __init__(self, nombre, hambre=100, felicidad=100, energia=100):
        self.nombre = nombre
        self.hambre = hambre
        self.felicidad = felicidad
        self.energia = energia

    def alimentar(self):
        self.hambre = min(100, self.hambre + 20)
        self.energia = max(0, self.energia - 10)
        self.felicidad = min(100, self.felicidad + 5)

    def jugar(self):
        self.felicidad = min(100, self.felicidad + 20)
        self.energia = max(0, self.energia - 20)
        self.hambre = max(0, self.hambre - 10)

    def dormir(self):
        self.energia = min(100, self.energia + 30)
        self.hambre = max(0, self.hambre - 10)

    def pasar_tiempo(self):
        self.hambre = max(0, self.hambre - 4)
        self.felicidad = max(0, self.felicidad - 3)
        self.energia = max(0, self.energia - 3)

    def mostrar_atributos(self):
        return (
            f"Hambre: {self.hambre} | "
            f"Felicidad: {self.felicidad} | "
            f"Energía: {self.energia}"
        )


class AppMascota:
    def __init__(self, root, mascota):
        self.root = root
        self.mascota = mascota
        self.root.title(f"Simulador - {self.mascota.nombre}")
        self.root.geometry("380x440")
        self.root.resizable(False, False)

        # Nombre y estado
        tk.Label(
            root,
            text=self.mascota.nombre,
            font=("Arial", 18, "bold"),
        ).pack(pady=(14, 2))

        self.lbl_mensaje = tk.Label(
            root,
            text="¡Listo para jugar!",
            font=("Arial", 11),
            fg="#333333",
        )
        self.lbl_mensaje.pack(pady=(0, 8))

        # Dibujo simple de la mascota (cambia de color según su estado)
        self.canvas = tk.Canvas(root, width=160, height=130, bg="#f4f4f4", highlightthickness=1)
        self.canvas.pack(pady=4)
        self.cara = self.canvas.create_oval(35, 20, 125, 110, fill="#f5b041", outline="#333", width=2)
        self.ojo_izq = self.canvas.create_oval(58, 50, 68, 60, fill="#222")
        self.ojo_der = self.canvas.create_oval(92, 50, 102, 60, fill="#222")
        self.boca = self.canvas.create_arc(58, 62, 102, 92, start=180, extent=180, style="arc", width=2)

        # Etiqueta resumen
        self.lbl_resumen = tk.Label(root, text="", font=("Arial", 10))
        self.lbl_resumen.pack(pady=(8, 6))

        # Barras de progreso
        marco_barras = tk.Frame(root)
        marco_barras.pack(fill="x", padx=30, pady=4)

        self.barra_hambre = self._crear_barra(marco_barras, "Hambre")
        self.barra_felicidad = self._crear_barra(marco_barras, "Felicidad")
        self.barra_energia = self._crear_barra(marco_barras, "Energía")

        # Botones de acción
        marco_botones = tk.Frame(root)
        marco_botones.pack(pady=16)

        tk.Button(marco_botones, text="Alimentar", width=10, command=self.accion_alimentar).grid(row=0, column=0, padx=5)
        tk.Button(marco_botones, text="Jugar", width=10, command=self.accion_jugar).grid(row=0, column=1, padx=5)
        tk.Button(marco_botones, text="Dormir", width=10, command=self.accion_dormir).grid(row=0, column=2, padx=5)

        self.actualizar_interfaz()
        self.ciclo_tiempo()

    def _crear_barra(self, parent, texto):
        tk.Label(parent, text=texto, anchor="w").pack(fill="x")
        barra = ttk.Progressbar(parent, orient="horizontal", length=300, mode="determinate", maximum=100)
        barra.pack(fill="x", pady=(0, 6))
        return barra

    def accion_alimentar(self):
        self.mascota.alimentar()
        self.lbl_mensaje.config(text=f"Le diste comida a {self.mascota.nombre}.")
        self.actualizar_interfaz()

    def accion_jugar(self):
        if self.mascota.energia < 15:
            self.lbl_mensaje.config(text="Está muy cansada para jugar. ¡Déjala dormir!")
            return
        self.mascota.jugar()
        self.lbl_mensaje.config(text=f"Jugaste con {self.mascota.nombre}.")
        self.actualizar_interfaz()

    def accion_dormir(self):
        self.mascota.dormir()
        self.lbl_mensaje.config(text=f"{self.mascota.nombre} descansó un rato.")
        self.actualizar_interfaz()

    def ciclo_tiempo(self):
        self.mascota.pasar_tiempo()
        if self.mascota.hambre <= 20:
            self.lbl_mensaje.config(text=f"¡{self.mascota.nombre} tiene mucha hambre!")
        elif self.mascota.energia <= 20:
            self.lbl_mensaje.config(text=f"¡{self.mascota.nombre} está agotada!")
        self.actualizar_interfaz()
        self.root.after(4000, self.ciclo_tiempo)

    def actualizar_interfaz(self):
        self.lbl_resumen.config(text=self.mascota.mostrar_atributos())
        self.barra_hambre["value"] = self.mascota.hambre
        self.barra_felicidad["value"] = self.mascota.felicidad
        self.barra_energia["value"] = self.mascota.energia

        promedio = (self.mascota.hambre + self.mascota.felicidad + self.mascota.energia) / 3
        if promedio >= 70:
            color = "#58d68d"
        elif promedio >= 40:
            color = "#f5b041"
        else:
            color = "#ec7063"
        self.canvas.itemconfig(self.cara, fill=color)


if __name__ == "__main__":
    ventana = tk.Tk()
    mi_mascota = Mascota("Rex")
    AppMascota(ventana, mi_mascota)
    ventana.mainloop()
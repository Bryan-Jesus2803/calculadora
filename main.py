import tkinter as tk
from calculadora_ui import CalculadoraUI
from unidades_ui import UnidadesUI

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora")
        self.geometry("400x500")
        self.minsize(320, 480)  # tamaño mínimo permitido

        #Barra superior donde se aloja el menú de opciones
        topbar = tk.Frame(self, height=40)
        topbar.pack(side="top", fill="x")
        self.menu_btn = tk.Button(topbar, text="☰", font=("Arial", 16), command=self.toggle_menu)
        self.menu_btn.pack(side="left", padx=6, pady=4)
        self.title_label = tk.Label(topbar, text="Calculadora", font=("Helvetica", 14))
        self.title_label.pack(side="left", padx=8)  

        #Creamos un sidebar (que esta oculto inicialmente)
        self.sidebar_width = 160
        self.sidebar = tk.Frame(self, bg="#f0f0f0", width=self.sidebar_width)
        self.sidebar.place(x=-self.sidebar_width, y=40, relheight=1)

        tk.Button(self.sidebar, text="Calculadora", command=lambda: self.show(self.calc, "Calculadora")).pack(fill="x", padx=6, pady=6)
        tk.Button(self.sidebar, text="Conversor de unidades", command=lambda: self.show(self.units, "Conversor de unidades")).pack(fill="x", padx=6, pady=6)

        # Contenedor de pantallas
        self.content = tk.Frame(self)
        self.content.pack(side="top", fill="both", expand=True)

        # Asegurar que el content crezca
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        # Pantallas
        self.calc = CalculadoraUI(self.content)
        self.units = UnidadesUI(self.content)

        for f in (self.calc, self.units):
            f.grid(row=0, column=0, sticky="nsew")

        # Mostrar primero la calculadora
        self.menu_visible = False
        self.show(self.calc, "Calculadora")

    # Mostrar/ocultar menú
    def toggle_menu(self):
        if self.menu_visible:
            self.sidebar.place(x=-self.sidebar_width, y=40)  # ocultar
            self.menu_visible = False
        else:
            self.sidebar.place(x=0, y=40)  # mostrar
            self.sidebar.lift()
            self.menu_visible = True

    # Cambiar de pantalla
    def show(self, frame, title=""):
        frame.tkraise()
        if title:
            self.title_label.config(text=title)
        if self.menu_visible:
            self.toggle_menu()

if __name__ == "__main__":
    app = App()
    app.mainloop()

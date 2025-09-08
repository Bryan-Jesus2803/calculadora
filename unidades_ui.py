"""
Este es el archivo que almacena la interfaz grafica del conversor de unidades
Lo que se busco hacer es emplear combobox, para que el usuario pueda elegir la unidad de medida
dentro de tres categorias longitud (donde puede seleccionar entre mm, centimetros, metros y kilometros), 
masa (que tiene las unidades de miligramos, gramos y kilogramos) y finalmente,
volumen (donde tenemos mililitros, litros, y galones), ademas generamos un teclado interactivo en pantalla
ademas de dar la opcion de ingresar los valores con el teclado.
El diseño se adapta al tamaño de la ventana

"""

import tkinter as tk
from tkinter import ttk #importamos ttk para usar combobox

#Como con la calculadora, este apartado es igual una pantalla reutilizable heredada de tk.frame
class UnidadesUI(tk.Frame):
    def __init__(self, parent): #inicializamos el frame y lo asociamos con el contenedor padre
        super().__init__(parent)
        self.tema = None  #Lo asignaremos luego con set_tema()

        #Diccionario de factores de conversión
        #Donde definimos las unidades de medida y como se categorizan, por simplicisidad emplee pocas unidades de medida
        #Aqui cada categoria tiene una unidad base con un factor = 1, por ejemplo en longitud son los metros
        self.conversiones = {
            "Longitud": {
                "mm": 0.001,
                "cm": 0.01,
                "m": 1,
                "km": 1000
            },
            "Masa": {
                "mg": 0.001,
                "g": 1,
                "kg": 1000
            },
            "Volumen": {
                "ml": 0.001,
                "l": 1,
                "gal": 3.785
            }
        }

        #Tipo de conversión actual, esto guarda la categoria seleccionada la cual la inicializamos en logintud
        self.tipo_actual = tk.StringVar(value="Longitud")

        #Las siguientes variables contienen los textos de las entradas
        self.var_origen = tk.StringVar()
        self.var_destino = tk.StringVar()

        #Seleccion de categoria, usamos un label para dar una pequea descripcion.  
        tk.Label(self, text="Tipo de conversión:").pack(pady=5)
        
        #Ademas de usar combobox para mostrar las categorias
        self.combo_tipo = ttk.Combobox(self, values=list(self.conversiones.keys()), #Esta seria la lista de categorias
                                       textvariable=self.tipo_actual, state="readonly") #Aquí evitamos el usuario ingrese texto e indicamos que la combobox y tipo_actual comparten valor
        self.combo_tipo.pack()
        #Usamos bind como un evento que ocurre cuando el usuario cambie la seleccion y llama a "actualizar_unidades" para recargar las opciones
        self.combo_tipo.bind("<<ComboboxSelected>>", self.actualizar_unidades)

        #Entrada de "origen"
        #Agrupamos el entry y el combobox horizontalmente, para mejorar la estetica y control de layout
        frame_origen = tk.Frame(self)
        frame_origen.pack(pady=10)

        #En el apartado de "entry" es donde el usuario puede ingresar sus valores manualmente ademas de con los botones de la pantalla
        self.entry_origen = tk.Entry(frame_origen, textvariable=self.var_origen, font=("Arial", 16)) #Sincronizamos el contenido del stringvar
        self.entry_origen.pack(side="left", padx=(15, 5)) #Estos son ajustes de alineacion
        #Esta parte es muy importante, ya que aqui escuchamos cada vez que el usuario suelta una tecla para que las conversiones se mantengan actualizadas en tiempo real.
        self.entry_origen.bind("<KeyRelease>", self.convertir_desde_origen) 
        
        self.unidad_origen = tk.StringVar()
        self.combo_origen = ttk.Combobox(frame_origen, textvariable=self.unidad_origen, state="readonly")
        self.combo_origen.pack(side="left", padx=(0, 15))

        #Entrada del "destino"
        #Como la idea es que tenga un funcionamiento simetrico las funciones son las mismas unicamente cambiamos el apartado de "origen" a "destino"
        frame_destino = tk.Frame(self)
        frame_destino.pack(pady=10)
        self.entry_destino = tk.Entry(frame_destino, textvariable=self.var_destino, font=("Arial", 16))
        self.entry_destino.pack(side="left", padx=(15, 5))
        self.entry_destino.bind("<KeyRelease>", self.convertir_desde_destino)

        self.unidad_destino = tk.StringVar()
        self.combo_destino = ttk.Combobox(frame_destino, textvariable=self.unidad_destino, state="readonly")
        self.combo_destino.pack(side="left", padx=(0, 15))

        self.active_entry = None
        self.entry_origen.bind("<FocusIn>", lambda e: self.set_active(self.entry_origen))
        self.entry_destino.bind("<FocusIn>", lambda e: self.set_active(self.entry_destino))      

        #Inicializamos los combos con el metodo actualizar_unidades
        #Con esto poblamos tanto combo_origen y combo_destino,
        #Inicialmente con los valores de la categoria de Longitud, ya que recordemos que fue la categoria con la que inicializamos
        self.actualizar_unidades()
        self.create_keypad()

    #Aquí obtenemos la categoria selccionada y actualizamos las unidades en funcion de la misma
    def actualizar_unidades(self, event=None):
        unidades = list(self.conversiones[self.tipo_actual.get()].keys()) #Obtenemos la unidades con base a la categoria que el usuario seleccionó 
        #Asignamos los valores de los combobox para que muestren las opciones, tanto en destino como en origen
        self.combo_origen["values"] = unidades
        self.combo_destino["values"] = unidades
        #Tambien asignamos dos unidades por defecto para iniciar, para evitar que esten vacios
        self.unidad_origen.set(unidades[0])
        self.unidad_destino.set(unidades[1])

    #Guardamos el entry que esta activo para que el teclado escriba en él
    def set_active(self, entry):
        self.active_entry = entry

    #Con este metodo convertimos entre unidades del diccionario establecido antes
    #De forma resumida aqui tomamos un valor string parseado a float, para hacer la operaciones necesarias con las unidades de origen y destino
    #Para ello empleamos una formula donde el valor ingresado se multiplica por el factor de la unidad de origen, despues se divide entre el valor de la unidad de destino
    def convertir(self, valor, u_origen, u_destino):
        #Usamos try y except para capturar posibles errores como texto no númerico, por dar un ejemplo
        try:
            valor = float(valor)
            base = valor * self.conversiones[self.tipo_actual.get()][u_origen]
            return base / self.conversiones[self.tipo_actual.get()][u_destino]
        except:
            return ""

    #Estos dos metodos son practicamente el mismo, estan hechos para que sin importar en que cuadro escriba el usuario se pueda realizar la conversion
    #Ademas usamos "round" para limitar la salida de decimales a 6 para mejorar legibilidad, sin problemas este valor podria cambiar el versiones posteriores

    #Si escribo en origen, convierto al destino
    def convertir_desde_origen(self, event=None):
        
        resultado = self.convertir(self.var_origen.get(), self.unidad_origen.get(), self.unidad_destino.get())
        if resultado != "":
            self.var_destino.set(str(round(resultado, 6)))
        else:
            self.var_destino.set("")
    
    #Si escribo en destino, convierto al origen
    def convertir_desde_destino(self, event=None):
        resultado = self.convertir(self.var_destino.get(), self.unidad_destino.get(), self.unidad_origen.get())
        if resultado != "":
            self.var_origen.set(str(round(resultado, 6)))
        else:
            self.var_origen.set("")

    #Ahora creamos el keypad, o los botenes de pantalla
    def create_keypad(self):
        #contenedor del teclado: que rellene y pueda expandir
        keypad = tk.Frame(self)
        keypad.pack(fill="both", expand=True, padx=10, pady=10)

        #Definimos la lista de botones y su posición (row, col)
        #El diseño sera de 5 filas x 3 columnas
        # fila 0: C (span 2 cols), ⌫
        # fila 1: 7,8,9
        # fila 2: 4,5,6
        # fila 3: 1,2,3
        # fila 4: 0 (span 2 cols), .
        botones = [
            ("C", self.clear, 0, 0), ("⌫", self.backspace, 0, 2),
            ("7", lambda: self.insert_value("7"), 1, 0), ("8", lambda: self.insert_value("8"), 1, 1), ("9", lambda: self.insert_value("9"), 1, 2),
            ("4", lambda: self.insert_value("4"), 2, 0), ("5", lambda: self.insert_value("5"), 2, 1), ("6", lambda: self.insert_value("6"), 2, 2),
            ("1", lambda: self.insert_value("1"), 3, 0), ("2", lambda: self.insert_value("2"), 3, 1), ("3", lambda: self.insert_value("3"), 3, 2),
            ("0", lambda: self.insert_value("0"), 4, 0), (".", lambda: self.insert_value("."), 4, 2),
        ]

        # Crear botones; si text == "" dejamos la celda vacía
        for text, cmd, row, col in botones:
            #Creamos los botones
            btn = tk.Button(keypad, text=text, command=cmd, font=("Helvetica", 18))
            # Si es el "0" o "C" lo dejamos que ocupe dos columnas
            if text == "0" or text == "C" :
                btn.grid(row=row, column=col, columnspan=2, padx=6, pady=6, sticky="nsew")
            #Caso contrario solo se generan normalmente
            else:
                btn.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")

        # Configuramos la cuadrícula para que las celdas crezcan
        total_rows = 5 #Establecemos un total de filas
        total_cols = 3 #Tambien un total de columnas
        for r in range(total_rows):
            keypad.grid_rowconfigure(r, weight=1)
        for c in range(total_cols):
            keypad.grid_columnconfigure(c, weight=1)

    #Aqui tambien vamos a agregar los metodos para el teclado de pantalla como con la calculadora
    def insert_value(self, char):
        #Insertamos los valores o un punto en el entry activo
        if not self.active_entry:
            return

        #Obtenemos el texto actual del entry
        current_text = self.active_entry.get()

        #Creamos una sentencia que impida ingresar más de un punto decimal
        if char == "." and "." in current_text:
            return

        #Si está en "0", lo remplazamos
        if current_text == "0":
            self.active_entry.delete(0, tk.END)
            self.active_entry.insert(tk.END, char)
        else:
            self.active_entry.insert(tk.END, char)
        
        if self.active_entry == self.entry_origen:
            self.convertir_desde_origen()
        elif self.active_entry == self.entry_destino:
            self.convertir_desde_destino()

    def backspace(self):
        if not self.active_entry:
            return
        current_text = self.active_entry.get()
        if len(current_text) > 1:
            self.active_entry.delete(len(current_text) - 1, tk.END)
        else:
            self.active_entry.delete(0, tk.END)
            self.active_entry.insert(0, "0")
    
        if self.active_entry == self.entry_origen:
            self.convertir_desde_origen()
        elif self.active_entry == self.entry_destino:
            self.convertir_desde_destino()

    def clear(self):
        if self.active_entry:
            self.active_entry.delete(0, tk.END)
            self.active_entry.insert(0, "0")
        
        if self.active_entry == self.entry_origen:
            self.convertir_desde_origen()
        elif self.active_entry == self.entry_destino:
            self.convertir_desde_destino()
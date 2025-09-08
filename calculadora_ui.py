"""
Aqui nos encontramos en la interfaz grafica de la calculadora, en este apartado podemos ver
las funciones basicas de cualquier calculadora, como suma, resta, multiplicación y división,
ademas de forma adicional se agrego la operacion correspondiente para calcular porcentaje y 
raíz cuadrada, ademas de agregar un boton de "." para el uso de decimales en las operaciones

Se arreglaron los botones y la interfaz para que se adaptara a al tamaño de la ventana, tambien 
permite la entrada de texto tanto por botones como por teclado.
"""

import tkinter as tk
from operaciones import *

class CalculadoraUI(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.expresion = "0"  # inicia en 0 por estética

        self.display = tk.Entry(
            self,
            font=("Helvetica", 24),
            bd=5,  # borde
            relief=tk.RIDGE,
            justify="right",
            width=15,
        )
        self._update_display()
        self.display.grid(row=0, column=0, columnspan=4, padx=8, pady=8, sticky="snwe")

        distribucion_botones = [
            ("C", 1, 0), ("%", 1, 1), ("√", 1, 2), ("⌫", 1, 3),
            ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("÷", 2, 3),
            ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("x", 3, 3),
            ("1", 4, 0), ("2", 4, 1), ("3", 4, 2), ("-", 4, 3),
            (".", 5, 0), ("0", 5, 1), ("=", 5, 2), ("+", 5, 3),
        ]

        for (text, row, col) in distribucion_botones:
            if text == "⌫":
                action = self.backspace
            elif text == "C":
                action = self.clear
            else:
                action = lambda ch=text: self.add_char(ch)

            boton = tk.Button(
                self,
                text=text,
                font=("Helvetica", 18),
                command=action,
            )
            boton.grid(row=row, column=col, padx=4, pady=4, sticky="nswe")

        # Ajuste dinámico de filas/columnas
        self.grid_rowconfigure(0, weight=0)
        for r in range(1, 6):
            self.grid_rowconfigure(r, weight=1)
        for c in range(4):
            self.grid_columnconfigure(c, weight=1)

    def add_char(self, char):
        if char == "=":
            self._resolver_operacion()

        elif char == ".":
            # Si ya hay un "." en el último número, no agregamos otro
            partes = self.expresion.split()
            ultimo_numero = partes[-1] if partes else self.expresion
            if "." in ultimo_numero:
                return  # evita múltiples puntos en el mismo número
            
            # Si el usuario empieza con ".", lo convertimos en "0."
            if self.expresion == "0":
                self.expresion = "0."
            else:
                self.expresion += "."    
        
        else:
            if self.expresion.endswith("%") and char.isdigit():
                self.expresion += "x" + str(char)
            else:
                if self.expresion == "0" and char.isdigit():
                    self.expresion = str(char)
                else:
                    self.expresion += str(char)
            self._update_display()

    def backspace(self):
        self.expresion = self.expresion[:-1] if self.expresion != "Error" else "0"
        if not self.expresion:
            self.expresion = "0"
        self._update_display()

    def clear(self):
        self.expresion = "0"
        self._update_display()

    def _update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expresion)

    def _resolver_operacion(self):
        try:
            if "+" in self.expresion:
                partes = self.expresion.split("+")
                numeros = list(map(float, partes))
                resultado = sumar(*numeros)
            elif "-" in self.expresion:
                partes = self.expresion.split("-")
                numeros = list(map(float, partes))
                resultado = restar(*numeros)
            elif "%" in self.expresion:
                partes = self.expresion.split("%", 1)
                numero = float(partes[0])
                resto = partes[1] if len(partes) > 1 else ""
                self.expresion = porcentaje(numero, resto)
                self._resolver_operacion()
                return
            elif "x" in self.expresion:
                partes = self.expresion.split("x")
                numeros = list(map(float, partes))
                resultado = multiplicar(*numeros)
            elif "÷" in self.expresion:
                partes = self.expresion.split("÷")
                numeros = list(map(float, partes))
                resultado = dividir(*numeros)
            elif "√" in self.expresion:
                numero = float(self.expresion.replace("√", ""))
                resultado = raiz_cuadrada(numero)
            else:
                resultado = self.expresion

            self.expresion = str(resultado)
            self._update_display()
        except Exception as e:
            print("Error en cálculo:", e)
            self.expresion = "Error"
            self._update_display()

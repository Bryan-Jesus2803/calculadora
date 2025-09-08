#Aquí almacenare todas las operaciones, la mayoria son con una sintaxis simple y corta
#Empleando "*args" para que acceda a una cantidad de argumentos indefinida y funciones de operaciones.
import math

def sumar(*args):
    if not args:
        return 0
    return sum(args)

def restar(*args):
    if not args:
        return 0
    return args[0] - sum(args[1:])

def multiplicar(*args):
    if not args:
        return 0
    return math.prod(args)

def dividir(*args):
    if not args:
        return 0
    resultado = args[0]
    for num in args[1:]:
        if num == 0:
            raise ZeroDivisionError("División por cero")
        resultado /= num
    return resultado

def porcentaje(num, resto=""):
    resultado = num / 100
    return str(resultado) + resto


def raiz_cuadrada(num):
    if num < 0:
        raise ValueError("No se puede calcular raíz cuadrada de un número negativo")
    return math.sqrt(num)
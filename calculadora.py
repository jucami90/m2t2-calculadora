import os
import sys

OPERACIONES = {
    "suma": lambda a, b: a + b,
    "resta": lambda a, b: a - b,
    "multiplicacion": lambda a, b: a * b,
    "division": lambda a, b: a / b,
    "potencia": lambda a, b: a ** b,
}


def leer_numero(nombre):
    valor = os.getenv(nombre)
    if valor is None:
        sys.exit(f"Error: falta la variable de entorno {nombre}")
    try:
        return float(valor)
    except ValueError:
        sys.exit(f"Error: {nombre}='{valor}' no es un número válido")


def main():
    autor = os.getenv("AUTOR", "desconocido")
    operacion = os.getenv("OPERACION", "suma").strip().lower()
    decimales = int(os.getenv("DECIMALES", "2"))

    if operacion not in OPERACIONES:
        sys.exit(f"Error: operación '{operacion}' no soportada. "
                 f"Opciones: {', '.join(OPERACIONES)}")

    a = leer_numero("NUM1")
    b = leer_numero("NUM2")

    if operacion == "division" and b == 0:
        sys.exit("Error: no se puede dividir entre cero")

    resultado = OPERACIONES[operacion](a, b)

    print("=== Calculadora M2T2 ===")
    print(f"Autor:      {autor}")
    print(f"Operación:  {operacion}")
    print(f"NUM1:       {a}")
    print(f"NUM2:       {b}")
    print(f"Resultado:  {round(resultado, decimales)}")


if __name__ == "__main__":
    main()
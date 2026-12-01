"""
"""

def generar_reporte():
    x = "Hola mundo"
    y = "Desde UTPL Loja"
    # print(f"{x} {y}")
    mensaje = f"{x} {y}"
    return mensaje

def sumar_valores_dos():

    a = input("Ingrese un número para operar: ") # 5
    b = input("Ingrese un número para operar: ") # 9
    a = int(a) # 5
    b = int(b)
    d = obtener_valor_fijo()
    c = a + b + d  # 14

    m = generar_reporte() # "Hola mundo Desde UTPL Loja"
    print(m) # Hola mundo Desde UTPL Loja
    return c

def obtener_valor_fijo():
    return 1000

if __name__ == "__main__":

    for i in range(0, 3):
        r = sumar_valores_dos()
        print(r)

    print("Aquí termina mi programa")

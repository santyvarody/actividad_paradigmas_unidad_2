def decorador(funcion):
    def operacion(a, b):
        resultado = funcion(a, b)
        print(f'el resultado es: {resultado}')
        return resultado
    return operacion

@decorador
def suma(a, b):
    return a + b

@decorador
def resta(a, b):
    return a - b

@decorador
def multiplicacion(a, b):
    return a * b

@decorador
def division(a, b):
    return a / b

print(f'SUMA: ')
suma(10, 10)

print(f'RESTA: ')
resta(10, 10)

print(f'MULTIPLICACION: ')
multiplicacion(10, 10)

print(f'DIVISION: ')
division(10, 10)
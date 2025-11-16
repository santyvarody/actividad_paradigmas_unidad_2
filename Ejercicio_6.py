n = int(input("Ingresa un número para sumar de 1 a n: "))

def suma_recursiva(n):
    if n == 1:
        return 1
    else:
        return n + suma_recursiva(n - 1)
    
print("La suma de los número de 1 a n es: ", suma_recursiva(n))


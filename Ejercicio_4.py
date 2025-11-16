def pares(n, m):
    
    if not (n > 0 and n < m and m > 0 and m > n):
        raise Exception("No es posible continuar con la operación")
    
    for num in range(n, m + 1):
        if num % 2 == 0:
            yield num

try:
    n = int(input("Ingresa n: "))
    m = int(input("Ingresa m: "))

    for numero in pares(n, m):
        print(numero)

except Exception as e:
    print(e)

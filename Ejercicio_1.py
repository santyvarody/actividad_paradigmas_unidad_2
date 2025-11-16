def factorial(numero):
    resultado = 1
    for i in range(1, numero + 1):
        resultado *= i
    return resultado

print(f'Factorial de 0: {factorial(0)}')
print(f'Factorial de 1: {factorial(1)}')
print(f'Factorial de 2: {factorial(2)}')
print(f'Factorial de 3: {factorial(3)}')
print(f'Factorial de 4: {factorial(4)}')
print(f'Factorial de 5: {factorial(5)}')
print(f'Factorial de 6: {factorial(6)}')
print(f'Factorial de 7: {factorial(7)}')
print(f'Factorial de 8: {factorial(8)}')
print(f'Factorial de 9: {factorial(9)}')
print(f'Factorial de 10: {factorial(10)}')
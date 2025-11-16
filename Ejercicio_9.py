def agregar_elemento(set1, elemento):
 set1.add(elemento)

def eliminar_elemento(set1, elemento):
 set1.discard(elemento)

conjunto = {1, 2, 3}

agregar_elemento(conjunto, 4)
eliminar_elemento(conjunto, 2)

resultado = conjunto

print('Pregunta 1: ¿Qué retorna el bloque de código?')
print(f'Respuesta: {resultado}\n')
print('Pregunta 2: ¿Cuántas funciones se declararon?')
print('Respuesta: Se declararon dos funciones, que son agregar_elemento() y eliminar_elemento()\n')
print('Pregunta 3: ¿Qué imprime en consola?')
print(f'Respuesta: No imprime nada, ya que no tiene ningun print(), pero si imprimiera el valor de resultado, imprimiria: {resultado}')
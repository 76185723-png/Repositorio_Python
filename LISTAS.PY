numeros = [10, 5, 7, 2, 1]

numero0 = 10
numero1 = 5
numero2 = 7
numero3 = 2
numero4 = 1

# Indexación de listas
numeros = [10, 5, 7, 2, 1]
print("contenido de la lista:", numeros)
print(numeros[2])

numeros = [10, 5, 7, 2, 1]
numeros[0] = 111
print("contenido de la lista:", numeros)
numeros[1] = numeros[4]
print("Nuevo contenido de la lista:", numeros)

print("\nLongitud de la lista:", len(numeros))
# Elimina elementos de una lista
del numeros[1]
print(len(numeros))
print(numeros)
print(numeros[1])

#No puedes acceder a un elemento que no existe
print(numeros[4])
numeros[4] = 1
pass

# Los índices negativos son legales
print(numeros)
print("Valor del indice -1 (el ultima de la lista)",numeros[-1])

# Los fundamentos de las listas
lista_sombrero = [1,2,3,4,5]
print(lista_sombrero)
lista_sombrero[2] = int(input("Ingrese un numero: "))
del lista_sombrero[-1]
print(lista_sombrero)
print("Longitud de la lista:",len(lista_sombrero))

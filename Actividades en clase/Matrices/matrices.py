#Mostrar todos los elementos de la matriz fila por fila
#•	Mostrar todos los elementos de la matriz elemento a elemento en columna 
#•	Mostrar todos los elementos de la matriz en formato de matriz
#•	Leer el último elemento de cada fila
  
matriz   = [[8,14,-6],
        [12,-7, 4],
        [-11, 3,21]]

print("Elementos de la matriz fila por fila:")
for fila in matriz:
    print(fila)

print("\nElementos de la matriz elemento a elemento en columna:")
for j in range(len(matriz[0])):
    for i in range(len(matriz)):
        print(matriz[i][j])

print("\nElementos de la matriz en formato de matriz:")
for fila in matriz:
    for elemento in fila:
        print(elemento, end="\t")
    print()

print("Ultimo elemento de cada fila:")
for fila in matriz:
    print(fila[-1])

#Llenar una matriz y leerla

filas = int(input("Ingrese el numero de filas: "))
columnas = int(input("Ingrese el numero de columnas: "))
matriz = []

for x in range (filas):
    matriz.append([])

    for i in range (columnas):
        valor = int(input("Ingrese el valor: "))
        matriz[x].append(valor)
        
for x in range (filas):
    for i in range (columnas):
        print (matriz[x][i], end = " , ")
    print ()
    

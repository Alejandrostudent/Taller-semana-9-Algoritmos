cantidad = int (input("Ingrese la cantidad de filas: "))

for i in range(cantidad):
    for j in range (cantidad):
        if (i == 0 or i == cantidad -1  or j == 0 or j == cantidad -1):
            print("*", end=" ")
        else:
            print (" ", end =" ")
        
    print ()
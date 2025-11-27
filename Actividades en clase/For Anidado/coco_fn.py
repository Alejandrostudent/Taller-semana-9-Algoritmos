

def letraC(valor):
    cantidad = valor
    for x in range (cantidad):
        print ("*", end =" ")
    print ()

    for i in range (cantidad):
        print ("*")
        
    for i in range(cantidad):
        print ("*", end =" ")
    print ()


def letraO(valor):
    cantidad = valor
    for x in range (cantidad):
        print ("*", end =" ")
    print()

    for i in range ( cantidad):
        print ("*       *")

    for i in range(cantidad):
        print ("*", end =" ")
    print()

cantidad= int (input("Ingrese la cantidad de arteriscos: "))
letraC(cantidad)
letraO(cantidad)
letraC(cantidad)
letraO(cantidad)
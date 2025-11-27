#triangulo con for anidado
base = int(input("Ingrese el tamaño de la base del triangulo: "))

for i in range(1, base + 1):
    print("*" * i)

#trianfulo con funcion
def dibujar_triangulo(bas):
    for i in range(1, bas + 1):

        print("*" * i) 
    
base = int(input("Ingrese el tamaño de la base del triangulo: "))
dibujar_triangulo(base)



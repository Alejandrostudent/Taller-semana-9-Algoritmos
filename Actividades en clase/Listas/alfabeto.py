#imprimir el abecedario sin las letras multiplos de 3
alfabeto  = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'ñ', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
nuevo_alfabeto = []

for i in range(len(alfabeto)):
  
    if (i + 1) % 3 != 0:
        nuevo_alfabeto.append(alfabeto[i])

print(nuevo_alfabeto)

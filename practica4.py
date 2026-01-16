'''
Pedir al usuario que ingrese 2 numeros repetidos y sin repetir 
los almacene en una lista y luego muestre la lista ordenada de menor a mayor,
también nos diga cuantos son repetidos y cuantas veces se repitieron 
separarlos entre pares e impares

de todos los num cual se repite y cual no
una lista de los pares y otra impares

'''
from collections import Counter

listaNum=[]
pares=[]
impares=[]

for i in range(5):
    pregunta = int(input("Teclea un número:"))
    listaNum.append(pregunta)    

print(listaNum) #Imprime la lista de numeros
listaNum.sort() #Ordena la lista de menor a mayor
print(listaNum) #Imprime lista ordenada

for i in listaNum:

    if i % 2 == 0:
        pares.append(i)
    else :
        impares.append(i)
conteo = Counter(listaNum)

print("Numeros repetidos")
print("Numero: Cantidad de veces que se repite")
print(Counter(listaNum))
print("Pares", pares)
print("impares", impares)

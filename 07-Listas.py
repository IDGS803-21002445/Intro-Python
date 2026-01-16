'''
Una lista es una secuencia de elementos.
Se crea con[]
'''

lista1=["Dario",33,9.5,True,"German",20.8]
print(lista1)#Imprime toda la lista
print(lista1[:])#Imprime toda la lista
print(lista1[2])#la posición 2
print(lista1[-1])# la posicón -1 en este caso 20.8
print(lista1[0:3])# de la posición 0 a la posición 3
print(lista1[3:])# de la posición 3 en adelante

lista1.append("Pedro")
print(lista1)
lista1.insert(2,"Ana")
print(lista1) 

lista1.extend(["uno", 1.1,False])
print(lista1)

lista1.remove(33)
print(lista1)
lista1.pop()#Elimina el ultimo de la lista
print(lista1)

lista2=["tres","cuatro"]
lista3=lista1 + lista2
print(lista3)

print(lista2*4)
lista4=[2,1,5,4,3]
print(lista4)
lista4.sort()#ordena la lista
print("De menor a mayor: ",lista4)


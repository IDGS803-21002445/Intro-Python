texto='desarrollo web profesional utl'

print(texto)
print(texto.lower()) 
print(texto.upper())
print(texto.title())
print(texto.find("al"))
print(texto.count("e"))

print(texto.replace("e","a"))

cadenaSeparada=texto.split(" ")
#encuentra las palabras separadas por el espacio y te da una lista
#En python no existen los arreglos acá se llaman listas

print(cadenaSeparada)
print(type(cadenaSeparada))
print (cadenaSeparada[3])
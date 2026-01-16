#import os
def function1():
    #os.system("cls")
    print("IDGS803 - Desarrollo web proesional")

def function2(nombre):
    print("Hola, ",nombre)

def function3(num1,num2):
    suma=num1+num2
    print(suma)
    return suma

def main():
    function1()
    function2("Juan Perez")
    function3(4,6)
    resultado=function3(2,3)
    print("El resultado es: ",resultado)

if __name__ == "main":
    print("Ejecutando el modulo 05-funciones.py")
    main()

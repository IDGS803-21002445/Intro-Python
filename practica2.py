'''
realiza un progrma que nos permita reaizar las operaxiones básicas 
Menu

'''
def suma(num1,num2):
    suma=num1+num2
    print(suma)
    return suma

def resta(num1,num2):
    resta=num1-num2
    print(resta)
    return resta

def multiplicacion(num1,num2):
    mul=num1*num2
    print(mul)
    return mul

def division (num1,num2):
    div=num1*num2
    print(div)
    return div

def main():

    print(" 1. Suma \n 2. Resta \n 3. Multipicación \n 4. división")
    option=int(input("Elige la operación a realizar:"))
    
    print("\n")

    num2= int(input("Teclea el primer número: "))
    num1= int(input("Teclea el segundo número: "))
    print("El resultado es: ")


    if option == 1:
        suma(num1,num2)

    if option == 2:
        resta(num1,num2)

    if option == 3:
        multiplicacion(num1,num2)

    if option == 4:
        division(num1,num2)

if __name__ == "__main__":
    print("Menú")
    main()
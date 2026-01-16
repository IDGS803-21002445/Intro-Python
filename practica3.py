""""
Pedir un numero al usuario y regresarle la tabla de multiplicar de ese numero
"""

numero = int(input("Dame un número: "))
res=0
for i in range(11):
    if i > 0:
        res=numero * i
        print(numero, "x",i,"=",res)
    

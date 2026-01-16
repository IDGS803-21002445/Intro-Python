'''
    Operación de multiplicación de a x b utilizando sumas 
    a = 3
    b = 4
    salida :  3+3+3+3=12 
'''
a = 4
b = 3
tem = ""
x = 0
x2=0
result = 0
while x < b:
    if x > 0:
        tem+=str("+")
    tem+=str(a)
    x+=1
    result+=a
    
tem+=str("=")
tem+=str(result)
print(tem)



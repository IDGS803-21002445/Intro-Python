class OperasBas:
    #declaración de las propiedades
    num1=0
    um2=0
    resultado=0
    #declaración del constructor this
    def __int__(self): #El self tiene que llevarlo forzosamente si no le vas a pasar parametros
        #si le vas a pasar parametros     def __int__(self,x,y): también se le pone
        self.num1=0
        self.um2=0
        #declaración de metodos clase

    def suma(self): #Estos son métodos de la clase
        self.resultado=self.num1+self.um2
        print("La suma es: {}".format(self.resultado))

    def resta(self): #Estos son métodos de la clase
        self.resultado=self.num1-self.um2
        print("La suma es: {}".format(self.resultado))
        
def main():
    obj=OperasBas(4,6)
    obj.suma()

if __name__ == "__main__":
    main()


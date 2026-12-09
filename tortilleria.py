class colaDinamica:
    def __init__(self):
        self.colad = []

    def enqueue(self, elemento):
        self.colad.append(elemento)
        print("Esta agregado en la fila: ",elemento)

    def dequeue(self):
        if len(self.colad) == 0:
            print("la fila esta vacia")
        else:
            eliminar = self.colad.pop(0)
            print("Turno actual: ",eliminar)

    def front(self):
        if len(self.colad)==0:
            print("Aun no hay turnos")
        else:
            print("El cliente siguiente es: ",self.colad[0])

    def rear(self):
        if len(self.colad)==0:
            print("Aun no hay turnos")
        else:
            print("El ultimo cliente es: ",self.colad[-1])

    def mostrar(self):
        print(self.colad)

micola = colaDinamica()
while True:
 print("-----MENU CLIENTES DE LA TORTILLERIA-----")
 print("1.- TOMAR TURNO (NOMBRE)")
 print("2.- SIGUIENTE TURNO")
 print("3.- ULTIMO TURNO")
 print("4.- TURNO ACTUAL")
 print("5.- MOSTRAR TURNOS")
 print("6.- SALIR")

 opcion = input("SELECCIONA UNA OPCION: ")
 if opcion == "1":
     cliente = input("Ingresa tu nombre para obtener un turno: ")
     micola.enqueue(cliente)


 elif opcion == "2":
     micola.front()
         
 elif opcion == "3":
     micola.rear()

 elif opcion == "4":
     micola.dequeue()

 elif opcion == "5":
     print("Los turnos de clientes es:",micola.mostrar())
 elif opcion == "6":
     print("---HAS SALIDO CORRECTAMENTE---")
     break
 else: 
     print("VALOR INCORRECTO")


#Lizette Vázquez Cortes 
    

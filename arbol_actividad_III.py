class Nodo:
     def __init__(self,dato):
         self.dato = dato
         self.izquierda = None
         self.derecha = None

def preorden (nodo):
    if nodo:
        print (nodo.dato, end= " ") #end es la raiz
        preorden(nodo.izquierda)
        preorden(nodo.derecha)
        
def inorden (nodo):
    if nodo:
        inorden(nodo.izquierda)
        print (nodo.dato, end= " ")     
        inorden(nodo.derecha)        

def posorden (nodo):
    if nodo:
        posorden(nodo.izquierda)
        posorden(nodo.derecha) 
        print (nodo.dato, end= " ") 
        
x = int(input("Ingresa el valor de la raiz: "))
y = int(input("Ingresa el valor del nodo izquierdo: "))              
a = int(input("Ingresa el valor del nodo derecho: "))
b = int(input("Ingresa el valor del nodo izquierdo, izquierdo: "))
c = int(input("Ingresa el valor del nodo izquierdo,derecho: "))
d = int(input("Ingresa el valor del nodo izquierdo:,derecho,izquierdo "))
e = int(input("Ingresa el valor del nodo izquierdo,derecho,derecho: "))
f = int(input("Ingresa el valor del nodo derecho,izquierdo: "))
g = int(input("Ingresa el valor del nodo derecho,derecho: "))
h = int(input("Ingresa el valor del nodo derecho,derecho,derecho: "))

raiz = Nodo(x)
raiz.izquierda = Nodo(y)
raiz.derecha = Nodo(a)
raiz.izquierda.izquierda = Nodo(b)
raiz.izquierda.derecha = Nodo(c)
raiz.izquierda.derecha.izquierda = Nodo(d)
raiz.izquierda.derecha.derecha = Nodo(e)
raiz.derecha.izquierda = Nodo(f)
raiz.derecha.derecha = Nodo(g)
raiz.derecha.derecha.derecha = Nodo(h)

while True:
      print("\n--- MENU PRINCIPAL ARBOLES---")
      print("1.-PREORDEN  ")
      print("2.- INORDEN")
      print("3.- POSORDEN")
      print("4.- SALIR ")
      
      opcion = input("SELECCIONA UNA OPCION: ")
       
      if opcion == "1":
         print("\n El preorden es:")
         preorden(raiz)

      elif opcion == "2":
          print("\n El inorden es:")
          inorden(raiz)
    
      elif opcion == "3":  
          print("\n El posorden es:")
          posorden(raiz) 
          

      elif opcion == "4":    
         print("HAS SALIDO CORRECTAMENTE")    
                                            
         break
      else:
         print("VALOR INCORRECTO")

#Lizette Vázquez Cortes 
    
           
               

class Nodo:
     def __init__(self,dato): #init declarar valores self mandar a llamar a la clase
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

#crear el arbol
raiz = Nodo(10)
raiz.izquierda = Nodo(5)
raiz.derecha = Nodo(6)
raiz.izquierda.izquierda = Nodo(8)
raiz.izquierda.derecha = Nodo(9)

print("\n El preorden es:")
preorden(raiz)

print("\n El inorden es:")
inorden(raiz)

print("\n El posorden es:")
posorden(raiz)

#Lizette Vázquez Cortes 
    



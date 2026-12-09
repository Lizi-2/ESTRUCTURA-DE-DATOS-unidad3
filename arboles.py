class Nodo:
    def __init__(self,dato):
        self.dato = dato
        self.izquierda = None
        self.derecha = None
#crear los nodos
raiz = Nodo(10)
raiz.izquierda = Nodo(3)
raiz.derecha = Nodo(20)

print("Raiz: ",raiz.dato)
print("Izquierda: ",raiz.izquierda.dato)
print("Derecha: ",raiz.derecha.dato)

#Lizette Vázquez Cortes 
    
        

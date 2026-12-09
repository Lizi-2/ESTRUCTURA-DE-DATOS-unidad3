class Nodo:
     def __init__(self,dato):
         self.dato = dato
         self.izquierda = None
         self.derecha = None

def insertar(raiz,dato):
    if raiz is None:
        return Nodo(dato)
    if dato < raiz.dato:
        raiz.izquierda = insertar(raiz.izquierda,dato)
    elif dato> raiz.dato:
        raiz.derecha = insertar(raiz.derecha,dato)
    return raiz

def buscar(raiz,dato):
    if raiz is None:
        return False
    if raiz.dato == dato:
        return True
    if dato < raiz.dato:
        return buscar(raiz.izquierda,dato)
    return buscar(raiz.derecha, dato)
    
#programa
raiz = None
numeros = [50,30,40,60,80,75]
for numero  in numeros:
    raiz = insertar(raiz,numero)
    
x = int(input("Ingresa el valor que deseas buscar: "))
print(buscar(raiz,x))   

#Lizette Vázquez Cortes 
    

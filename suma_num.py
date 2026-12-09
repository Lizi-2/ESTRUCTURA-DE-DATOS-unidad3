#suma de numeros 

def suma_numeros(n):
    if n <=0:
        return 0
    return n + suma_numeros(n-1)

x = int(input("Ingresa el numero que deseas sumar: "))
print(suma_numeros(x))

print("--------------------------------------------------")

#sumar elementos de una lista

def sumar_lista(lista):
    if not lista:
        return 0
    return lista[0] + sumar_lista (lista[1:])


p= (input("Ingresa numeros separados por un espacio: "))
#para que separe por espacio el for hace recorrido y el split los separa 
b= [int(x) for x in p.split()]
print (sumar_lista(b))



print("--------------------------------------------------")
#maximo comun divisor 
def mcd(a, b):
    if b==0:
        return a
    return mcd(b, a % b) #% secuencia de divisiones que va a realizar hasta llegar al numero minimo

#siempre se tiene que mandar a traer dentro de la impresion 
a= int (input("Ingresa el numero a: "))
b= int  (input("Ingresa el numero b: "))      
print (mcd(a, b))


print("--------------------------------------------------")

def sumar_digitos(num):
    if num==0:
        return 0
    return (num % 10) + sumar_digitos(num//10)  #// significa separar digitos #10 siempre va a ser la base de decimal

s= int(input("Ingresa un numero: "))
print (sumar_digitos(s))


print("--------------------------------------------------")

#decimal a binario 
def decimal_binario(dec):
    if dec < 2:
        return str(dec)  #str conversion a string 
    return decimal_binario(dec // 2) + str(dec % 2)

deci=int (input("Ingresa el numero que deseas convertir: "))
print (decimal_binario(deci))

    
print("--------------------------------------------------")

#arbol recorrido inorden 
class Nodo:
     def __init__(self, valor, izq=None, der=None):
         self.valor, self.izq, self.der =valor, izq, der

def recorrer_inorden(nodo):
    if nodo is None:
        return 
    recorrer_inorden(nodo.izq)
    print (nodo.valor, end=" ")
    recorrer_inorden(nodo.der)

izq1= int(input("Ingresa el lado izquierdo: "))
raiz= int (input("Ingresa la raiz: "))
der1=int (input("Ingresa el lado derecho: "))
arbol1= Nodo(raiz, Nodo(izq1), Nodo(der1))
recorrer_inorden(arbol1)

#pedir numeros hasta que el usuario diga alto
def sumar_entradas():
  dato = input("Ingresa un numero o (escribe fin para terminar): ")
  if dato.lower() == "fin":
    return 0
  return int(dato) + sumar_entradas()
print("Total acumulado: ",sumar_entradas())

#contraseña con intentos limitados
def pedir_clave(intentos = 3):
  if intentos == 0:
    print("cuenta bloqueada")
    return False
  clave = input("ingresa la contraseña ({intentos}) intentos):" )
  if clave == "1234":
    print("Acceso otorgado")
    return True
  return pedir_clave(intentos -1)
pedir_clave()

#eliminar vocales
def eliminar_vocales(texto):
  if not texto:
    return ""
  if texto[0].lower() in "aeiou":
    return eliminar_vocales(texto[1:])
  return texto[0] + eliminar_vocales(texto[1:])
print(eliminar_vocales("python pro"))

#Lizette Vázquez Cortes 
    

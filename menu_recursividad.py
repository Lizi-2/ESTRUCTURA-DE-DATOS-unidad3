#recursividad (def)
def cuenta_regresiva(n):
    if n<=0:
        print("No es posible hacer la cuenta")
    else:
        print(n)
        cuenta_regresiva(n-1)



def sumar(numeros):
    if len(numeros) == 0:
        return 0
    return numeros[0] + sumar(numeros[1:])


def factorial(x):
    if x ==0 or x==1:
        return 1
    return x * factorial(x-1)


def palindromo(texto):
    texto = texto.lower().replace(" ","")
    if len(texto) <=1:
        return True
    if texto[0] != texto[-1]:
        return False
    return palindromo(texto[1:-1])



def invertir(texto1):
    if len(texto1)<=1:
        return texto1
    return invertir(texto1[1:]) + texto1


def potencia(base,exponente):
    if exponente == 0:
        return 1
    return base * potencia(base,exponente -1)

#suma de numeros 

def suma_numeros(n):
    if n <=0:
        return 0
    return n + suma_numeros(n-1)




#sumar elementos de una lista

def sumar_lista(lista):
    if not lista:
        return 0
    return lista[0] + sumar_lista (lista[1:])







#maximo comun divisor 
def mcd(a, b):
    if b==0:
        return a
    return mcd(b, a % b) #% secuencia de divisiones que va a realizar hasta llegar al numero minimo





def sumar_digitos(num):
    if num==0:
        return 0
    return (num % 10) + sumar_digitos(num//10)  #// significa separar digitos #10 siempre va a ser la base de decimal






#decimal a binario 
def decimal_binario(dec):
    if dec < 2:
        return str(dec)  #str conversion a string 
    return decimal_binario(dec // 2) + str(dec % 2)



    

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



#pedir numeros hasta que el usuario diga alto
def sumar_entradas():
  dato = input("Ingresa un numero o (escribe fin para terminar): ")
  if dato.lower() == "fin":
    return 0
  return int(dato) + sumar_entradas()


#contraseña con intentos limitados
def pedir_clave (intentos = 3):
  if intentos == 0:
    print("cuenta bloqueada")
    return False
  clave = input(f"ingresa la contraseña ({intentos}) intentos):" )
  if clave == "1234":
    print("Acceso otorgado")
    return True
  return pedir_clave(intentos -1)


#eliminar vocales
def eliminar_vocales(texto):
  if not texto:
    return ""
  if texto[0].lower() in "aeiou":
    return eliminar_vocales(texto[1:])
  return texto[0] + eliminar_vocales(texto[1:])

suma = []
while True:
      print("--- MENU PRINCIPAL ---")
      print("1.-CUENTA REGRESIVA  ")
      print("2.- SUMAS")
      print("3.- FACTORIAL")
      print("4.- PALINDROMO  ")
      print("5.- INVERTIR")
      print("6.- POTENCIAS")
      print("7.- SUMA NUMEROS")
      print("8.- SUMA LISTA ")
      print("9.- MAXIMO COMUN DIVISOR   ")
      print("10.- SUMAR DIGITOS ")
      print("11.- CONVERTIR DE DECIMAL A BINARIO")
      print("12.- RECORRIDO INORDEN (ARBOL)")
      print("13.-  SUMAR ENTRADAS")
      print("14.- PEDIR CLAVE")
      print("15.- ELIMINAR VOCALES")
      print("16.- SALIR")
      
      opcion = input("SELECCIONA UNA OPCION: ")

              
      if opcion == "1":
         num = int(input("Ingresa el numero del cual inicie la cuenta regresiva: "))  
         cuenta_regresiva(num)

      elif opcion == "2":
         for i in range(3):
          num1 = int(input ("Agrega un numero que quieras sumar: "))
          suma.append(num1)
        
         print(sumar(suma))
               
        
      elif opcion == "3":   
          n = int(input("Ingresa el numero para el factorial: "))
          print(factorial(n))  

      elif opcion == "4":    
          x = input("Ingresa la palabra o frase que quieras saber si es un palidromo: ")
          print(palindromo(x))
                
      elif opcion == "5":   
          palabra= input("Ingresa la palabraque quieras invertir: ")
          invertir(palabra) 

      elif opcion == "6":  
          b = int( input("Ingresa la base: "))
          e = int(input("Ingresa el exponente: "))
          print(potencia(b,e))

      elif opcion == "7":
          x = int(input("Ingresa el numero que deseas sumar: "))
          print(suma_numeros(x))
      elif opcion == "8":
          p= (input("Ingresa numeros separados por un espacio: "))
          l= [int(x) for x in p.split()]
          print (sumar_lista(l))
          
      elif opcion == "9":
         a= int (input("Ingresa el numero a: "))
         b= int  (input("Ingresa el numero b: "))      
         print (mcd(a, b))

      elif opcion == "10":
          s= int(input("Ingresa un numero: "))
          print (sumar_digitos(s))
          
      elif opcion == "11":
          deci=int (input("Ingresa el numero que deseas convertir: "))
          print (decimal_binario(deci))
      elif opcion == "12":
          izq1= int(input("Ingresa el lado izquierdo: "))
          raiz= int (input("Ingresa la raiz: "))
          der1=int (input("Ingresa el lado derecho: "))
          arbol1= Nodo(raiz, Nodo(izq1), Nodo(der1))
          recorrer_inorden(arbol1)
         
      elif opcion == "13":
          print("Total acumulado: ",sumar_entradas())
      elif opcion == "14":
          pedir_clave()
      elif opcion == "15":
          voc = input("Ingresa la palabra que deseas eliminar vocales: ")
          print(eliminar_vocales(voc))
          
      elif opcion == "16":      
          print("HAS SALIDO CORRECTAMENTE")    
                                  
          break
      else:
         print("VALOR INCORRECTO")

    #Lizette Vázquez Cortes 
    

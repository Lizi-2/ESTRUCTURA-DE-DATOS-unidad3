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
suma = []
aa = int(input("ingresa los numeros que deseas sumar: " ))

print(sumar(suma))

def factorial(x):
    if x ==0 or x==1:
        return 1
    return x * factorial(x-1)
print(factorial(3))

def palindromo(texto):
    texto = texto.lower().replace(" ","")
    if len(texto) <=1:
        return True
    if texto[0] != texto[-1]:
        return False
    return palindromo(texto[1:-1])

x = input("ingresa la frase: ")
print(palindromo(x))

def invertir(texto1):
    if len(texto1)<=1:
        return texto1
    return invertir(texto1[1:]) + texto1

print(invertir("python"))

def potencia(base,exponente):
    if exponente == 0:
        return 1
    return base * potencia(base,exponente -1)

b = int( input("Ingresa la base: "))
e = int(input("Ingresa el exponente: "))
print(potencia(b,e))

#Lizette Vázquez Cortes 
    

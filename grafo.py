x = {
    "A":["B","C"],
    "B":["A","D"],
    "C":["A","D"],
    "D":["B","C"]
}

print(x)

liz = {}
def agregar_vertice(vertice):
    if vertice not in liz:
        liz[vertice]=[]
def agregar_arista(origen,destino):
    agregar_vertice(origen)
    agregar_vertice(destino)
    liz[origen].append(destino)
    liz[destino].append(origen)

#agregar conexiones
agregar_arista("A","B")
agregar_arista("A","C")
agregar_arista("B","D")
agregar_arista("C","D")
print(liz)

#Lizette Vázquez Cortes 
    

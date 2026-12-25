productos = [
    {"nombre": "Laptop", "precio": 800, "categoria": "Equipos"},
    {"nombre": "Mouse Gamer", "precio": 30, "categoria": "Accesorios"},
    {"nombre": "Teclado Mecánico", "precio": 70, "categoria": "Accesorios"},
    {"nombre": "Monitor 4K", "precio": 350, "categoria": "Equipos"},
    {"nombre": "Pad Mouse", "precio": 15, "categoria": "Accesorios"}
]

def procesar_tienda(lista):
    for producto in lista:
        if producto == lista["categoria": "Equipos"]:
            precio_final = lista["precio"] * 0.90
        else:
            precio_final = lista["precio"]
        premium = []
        if precio_final >= 100:
            premium.append[precio_final]
    return lista, premium

lista_modificada, caro = procesar_tienda(productos)

print(f"Este es el catalogo con sus descuentos aplicados a productos de la categoria |Equipo| {lista_modificada}")
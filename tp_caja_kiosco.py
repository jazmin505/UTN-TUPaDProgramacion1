#actividad1 "caja del kiosco"
print("Bienvenido")
nombre = ""
while not nombre.isalpha( ):
    nombre = input("Ingrese nombre del cliente: ")

    if not nombre.isalpha( ):
        print("Solo se permiten letras")
    
productos = input("Ingrese la cantidad de productos: ")
while not productos.isdigit( ) or int(productos) <= 0:
    print("Error, debe ser un número mayor a 0")
    productos = input("Ingrese la cantidad de productos: ")
productos = int(productos)

total_condescuento = 0
total_sindescuento = 0

for i in range (1, productos + 1):
    print(f"/nproducto {i}")
    
    precio = input("Precio: ")
    while not precio.isdigit( ):
        print("Error: ingrese un número: ")
        precio = input("Ingrese un número: ")

    precio = int(precio)

    descuento = input("¿Tiene descuento? (s/n): ").lower( )
    while descuento not in ["s","n"]:
        print("Error, solo s o n.")
        descuento = input("¿Tiene descuento? (s/n): ").lower( )


    total_sindescuento += precio

    if descuento == "s":
        precio_condesc = precio * 0.9
    else:
        precio_condesc = precio 

    total_condescuento += precio_condesc

Ahorro = total_sindescuento - total_condescuento
promedio = total_condescuento / productos

print("/n--- RESULTADOS ---")
print(f"Total sin descuentos: {total_sindescuento}")

print(f"Total con descuentos: {total_condescuento: .2f}")
print(f"Ahorro: {Ahorro:.2f}")
print(f"Promedio por producto:{promedio:.2f}")
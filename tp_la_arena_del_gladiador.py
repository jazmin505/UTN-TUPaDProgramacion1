#actividad5 "La arena del gladiador"

print("--- BIENVENIDO A LA ARENA ---")

# NOMBRE
nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha( ):
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

# VARIABLES
vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_jugador = 15
danio_enemigo = 12
turno_jugador = True

print("\n=== INICIO DEL COMBATE ===")

# COMBATE
while vida_jugador > 0 and vida_enemigo > 0:

    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

    # TURNO JUGADOR
    print("\nElige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    opcion = input("Opción: ")

    # VALIDAR
    while not opcion.isdigit():
        print("Error: Ingrese un número válido.")
        opcion = input("Opción: ")

    opcion = int(opcion)

    while opcion < 1 or opcion > 3:
        print("Error: opción inválida.")
        opcion = input("Opción: ")
        while not opcion.isdigit():
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")
        opcion = int(opcion)

    # ACCIONES
    if opcion == 1:
        # ATAQUE PESADO
        if vida_enemigo < 20:
            danio = danio_jugador * 1.5
        else:
            danio = danio_jugador

        vida_enemigo -= int(danio)
        print(f"¡Atacaste al enemigo por {danio} puntos de daño!")

    elif opcion == 2:
        # RAFAGA
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")

    elif opcion == 3:
        # CURAR
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("Te curaste 30 puntos!")
        else:
            print("¡No quedan pociones!")

    # SI EL ENEMIGO SIGUE VIVO, ATACA
    if vida_enemigo > 0:
        vida_jugador -= danio_enemigo
        print(f"¡El enemigo contraataca por {danio_enemigo} puntos!")

# RESULTADO FINAL
if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
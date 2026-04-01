#actividad4 "Escape room: la bóveda"

energia = 100
tiempo = 12
cerraduras = 0
alarma = False
codigo = ""
racha_forzar = 0

nombre = input("Nombre del agente: ")
while not nombre.isalpha( ):
    print("Error, solo letras")
    nombre = input("Nombre del agente: ")

while energia > 0 and tiempo > 0 and cerraduras < 3:

    if alarma and tiempo <= 3:
        print("Sistema bloqueado por alarma. PERDISTE.")
        break

    print("----ESTADO----")
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras)
    print("Alarma:", alarma)

    print("1) Forzar cerradura")
    print("2) Hackear panel")
    print("3) Descansar")

    opcion = input("Opción: ")
    while not opcion.isdigit( ):
        print("Error, número inválido")
        opcion = input("Opción: ")

    opcion = int(opcion)

    if opcion < 1 or opcion > 3:
        print("Error,fuera de rango")
        continue


    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        if racha_forzar == 3:
            print("La cerradura se trabó, alarma activada.")
            alarma = True
            racha_forzar = 0
            continue

        if energia < 40:
            num = input("Riesgo de alarma (1-3): ")
            while not num.isdigit( ):
                num = input("Ingrese un número válido")
            num = int(num)

            if num == 3:
                alarma = True
                print("¡Se activo la alarma!")
                continue

        if not alarma:
            cerraduras += 1
            print("Abriste una cerradura")


    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        print("Hackeando")
        for i in range(4):
            codigo += "A"
            print("Progreso:", codigo)

        if len(codigo) >= 8 and cerraduras < 3:
            cerraduras += 1
            print("Se abrió una cerradura automáticamente")


    elif opcion == 3:
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        racha_forzar = 0

        if alarma:
            energia -= 10
            print("La alarma te afecta, -10 de energía")


if cerraduras == 3:
    print("---VICTORIA---¡Abriste la bóveda!")        

elif energia <= 0 or tiempo <= 0:
    print("---DERROTA---¡Te quedaste sin recursos!")    

        

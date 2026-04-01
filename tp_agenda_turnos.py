#actividad3 "Agenda de turnos con nombres"

operador = input("Nombre del operador: ")
while not operador.isalpha( ):
    print("Error. Solo letras.")
    operador = input("Nombre del operador: ")

lunes1= ""
lunes2= ""
lunes3= ""
lunes4= ""

martes1= ""
martes2= ""
martes3= ""

salir = False

while not salir:
    print("1) Reservar tu turno")
    print("2) Cancelar turno")
    print("3) Ver agenda del día")
    print("4) Ver resumen general")
    print("5) Cerrar sistemas")

    opcion = input("Opcion: ")
    if not opcion.isdigit( ):
        print("Error, ingrese un número.")
        continue
    opcion = int(opcion)

    if opcion < 1 or opcion > 5:
        print("Error, fuera de rango.")
        continue

    if opcion == 1:
        dia = input("Día (1- Lunes, 2- Martes): ")
        if dia == "1":
            nombre = input("Nombre del paciente: ")
            while not nombre.isalpha( ):
                print("Error, solo letras")
                nombre = input("Nombre del paciente: ")

            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Paciente ya existe en Lunes")

            else:
                if lunes1 == "":
                    lunes1 = nombre
                elif lunes2 == "":
                    lunes2  = nombre
                elif lunes3 == "":
                    lunes3 = nombre
                elif lunes4 == "":
                    lunes4 = nombre
                else:
                    print("No hay cupos en Lunes")

        elif dia == "2":
            nombre = input("Nombre del paciente: ")
            while not nombre.isalpha( ):
                print("Error, solo letras")
                nombre = input("Nombre del paciente: ")

            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Paciente ya existe en Martes")
            else:
                if martes1 == "":
                    mares1 = nombre
                elif martes2 == "":
                    martes2  = nombre
                elif martes3 == "":
                    martes3 = nombre
                else:
                    print("No hay cupos en Martes")

    
    elif opcion == 2:
        dia = input("Día (1- Lunes, 2- Martes): ")
        nombre = input("Nombre del paciente: ")
        while not nombre.isalpha( ):
            print("Error, solo letras")
            nombre = input("Nombre del paciente: ")

        if dia == "1":
            if nombre == lunes1:
                lunes1 = ""
            elif nombre == lunes2:
                lunes2 = ""
            elif nombre == lunes3:
                lunes3 = ""
            elif nombre == lunes4:
                lunes4 = ""
            else:
                print("No encontrado")

        elif dia == "2":
            if nombre == martes1:
                martes1 = ""
            elif nombre == martes2:
                martes2 = ""
            elif nombre == martes3:
                martes3 = ""
            else:
                print("No encontrado")


    elif opcion == 3:
        dia = input("Día (1- Lunes, 2- Mates): ")

        if dia == "1":
            print("Turno 1:", lunes1 if lunes1 != "" else "Libre")
            print("Turno 2:", lunes2 if lunes2 != "" else "Libre")
            print("Turno 3:", lunes3 if lunes3 != "" else "Libre")
            print("Turno 4:", lunes4 if lunes4 != "" else "Libre")

        elif dia == "2":
            print("Turno 1:", martes1 if martes1 != "" else "Libre")
            print("Turno 2:", martes2 if martes2 != "" else "Libre")
            print("Turno 3:", martes3 if martes3 != "" else "Libre")


    elif opcion == 4:
        ocupados_lunes = 0
        if lunes1 != "": ocupados_lunes +=1
        if lunes2 != "": ocupados_lunes +=1
        if lunes3 != "": ocupados_lunes +=1
        if lunes4 != "": ocupados_lunes +=1

        ocupados_martes = 0
        if martes1 != "": ocupados_martes +=1
        if martes2 != "": ocupados_martes +=1
        if martes3 != "": ocupados_martes +=1


        print("Lunes:", ocupados_lunes, "ocupados,", 4 - ocupados_lunes, "libres")
        print("Martes:", ocupados_martes, "ocupados,", 3 - ocupados_martes, "libres")

        if ocupados_lunes > ocupados_martes:
            print("Más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Más turnos: Martes")
        else:
            print("Empate")


    elif opcion == 5:
        print("Sistema cerrado")
        salir = True
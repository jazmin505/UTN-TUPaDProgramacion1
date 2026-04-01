#activisdad2 "Acceso al campus y menú seguro"

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

while intentos < 3 and not acceso:
    print(f"intento {intentos + 1}/3")

    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
    else:
        print("Error: credenciales inválidas")
        intentos += 1 

if not acceso:
    print("Cuenta bloqueada")

while acceso:
    print("1) Estado")
    print("2) Cambiar clave")
    print("3) Mensaje")
    print("4) Salir")

    opcion = input("Opción: ")

    if not opcion.isdigit( ):
        print("Error: ingrese un número válido .")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 4:
        print("Error: opción fuera de rango .")
        continue
    
    if opcion == 1:
        print("Inscripto")
    
    elif opcion == 2:
        nueva = input("Nueva clave: ")
        
        if len(nueva) < 6:
            print("Error: mínimo 6 caracteres. ")
        else: 
            confirmar = input("Confirmar clave: ")

            if nueva == confirmar:
                clave_correcta = nueva
                print("Clave cambiada con éxito")
            
            else:
                print("Error: las claves no coinciden")

    elif opcion == 3:
        print("¡Seguí así, vas muy bien!")

    elif opcion == 4:
        print("Saliendo...")
        break
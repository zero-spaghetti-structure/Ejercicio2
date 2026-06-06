import os, time

print("¡Bienvenido al sistema de gestión de cupos del Gimnasio Titan!")
time.sleep(1)
os.system("cls")

print("""*** MENU PRINCIPAL ***
1.- Cupos disponibles.
2.- Realizar reserva.
3.- Cancelar reserva.
4.- Historial de reservas.
5.- Salir""")

cupos_max = 75
cupos_disponibles = 75
historial = []

while True:    
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        print(f"Cupos disponibles: {cupos_disponibles}")
    elif opcion == "2":
        try:
            cantidad = int(input("Ingrese la cantoidad de matriculas a reservar: "))
            if cantidad < 0:
                print("Ingrese un numero entero positivo")
                break
            elif cantidad > 0 and cantidad <= cupos_disponibles:
                cupos_disponibles -= cantidad
                historial.append(cantidad)
                print("Reserva realizada exitosamente")    
        except ValueError:
            print("Ingrese un numero entero positivo")            
    elif opcion == "3":
        try:
            cantidad_cancelar = int(input("Ingrese la cantidad de matricula a cancelar: "))
            reservvados = cupos_max - cupos_disponibles
            if cantidad_cancelar < 0:
                print("Ingrese un numero entero positivo")
                break
            elif cantidad_cancelar > 0 and cantidad_cancelar <= reservvados:
                cupos_disponibles += cantidad_cancelar
                historial.append(-cantidad_cancelar)
                print("Reserva cancelada exitosamente")
        except ValueError:
            print("Ingrese un numero entero positivo")
            break
    elif opcion == "4":
        total = 0 
        for i in range(len(historial)):
            movimientos = historial[i]
            if movimientos >0:
                total = total + movimientos
            else:
                total = total - movimientos
                print(f"Reservas activas actuales: {total}")
    elif opcion == "5":
        print("Gracias por utilizar nuestro software, hasta la próxima")
        break
    else:
        print("Opción no válida, por favor seleccione una opción del menú.")

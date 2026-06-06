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
cupos_disp = 75
historial = []

while True:    
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        pass
    elif opcion == "2":
        pass
    elif opcion == "3":
        pass
    elif opcion == "4":
        pass
    elif opcion == "5":
        print("Gracias por utilizar nuestro software, hasta la próxima")
    else:
        print("Opción no válida, por favor seleccione una opción del menú.")
        break
                
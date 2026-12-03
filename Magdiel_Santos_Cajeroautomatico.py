
PIN_CORRECTO = "1266"
saldo = 100.00
autenticado = False

print("       BIENVENIDO AL CAJERO")

# Ciclo for permite un maximo de tres intentos para ingresar el PIN
for intento in range(1, 4):
    pin = input(f"Ingrese su PIN (intento {intento} de 3): ")
# Usando el ciclo if y else para las dos condiciones de del pin correcto y los intentos en caso de que no ponga el pin correcto
    if pin == PIN_CORRECTO:
        print("\nPIN correcto. Acceso autorizado.")
        autenticado = True
        break
    else:
        intentos_restantes = 3 - intento
        if intentos_restantes > 0:
            print(f"PIN incorrecto. Le quedan {intentos_restantes} intento(s).")
        else:
            print("Ha agotado los 3 intentos. Acceso bloqueado.")

# WHILe uso para mantener  el menu activo mientras el usuario no salga
if autenticado:
    while True:
        print("\n OPCIONES ")
        print("1. Consultar saldo")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Salir")

        opcion = input("Seleccione una opcion (1-4): ")

        # Ciclos if,elif, else para la validacion de las opciones elegidas
        if opcion == "1":
            print(f"Su saldo actual es: ${saldo:.2f}")

        elif opcion == "2":
            try:
                monto = float(input("Ingrese el monto a depositar: $"))
                if monto > 0:
                    saldo += monto
                    print(f"Deposito realizado. Nuevo saldo: ${saldo:.2f}")
                else:
                    print("Error: el monto debe ser mayor que cero.")
            except ValueError:
                print("Error: escriba una cantidad numerica valida.")

        elif opcion == "3":
            try:
                monto = float(input("Ingrese el monto a retirar: $"))
                if monto <= 0:
                    print("Error: el monto debe ser mayor que cero.")
                elif monto > saldo:
                    print("Fondos insuficientes. No se realizo el retiro.")
                else:
                    saldo -= monto
                    print(f"Retiro realizado. Nuevo saldo: ${saldo:.2f}")
            except ValueError:
                print("Error: escriba una cantidad numerica valida.")
        elif opcion == "4":
            print("Gracias por utilizar el cajero. Hasta pronto.")
            break
        else:
            print("Opcion no valida. Seleccione una opcion del 1 al 4.")
print("\nPrograma finalizado.")
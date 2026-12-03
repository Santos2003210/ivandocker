
print(" Bienvenido al sistema de evaluación de Ingenerias")


# Mostrar las carreras disponibles
print("\nClaves Disponible:")
print("1. Ingenieria Civil")
print("2. Ingenieria Mecanica")
print("3. Ingenieria Electrica")
print("4. Ingenieria en Sistemas")

# Solicitar datos al usuario
try:
    clave = int(input("\nIngresa la clave de la carrera (1-4): "))
    edad = int(input("Ingresa la edad del estudiante: "))
    promedio = float(input("Ingresa el promedio del estudiante: "))

    # Primera condición: validar la clave
    if clave >= 1 and clave <= 4:

        # Segunda condición: validar la edad
        if edad >= 17:

            # Tercera condición: validar el promedio según la carrera

            if clave == 1:
                carrera = "Ingenieria Civil"
                promedio_minimo = 7.5

            elif clave == 2:
                carrera = "Ingenieria Mecánica"
                promedio_minimo = 8.0

            elif clave == 3:
                carrera = "Ingenieria Eléctrica"
                promedio_minimo = 8.5

            else:
                carrera = "Ingenieria en Sistemas"
                promedio_minimo = 7.0

            # Validar el promedio
            if promedio >= promedio_minimo:
                print("Fue Aprobado")
                print(f"Carrera: {carrera}")
                print(f"Edad: {edad}")
                print(f"Promedio: {promedio}")
                print(f"Promedio mínimo requerido: {promedio_minimo}")
                print("El estudiante cumple con todos los requisitos.")
            else:
                print("Fue Rechazado")
                print(f"Carrera: {carrera}")
                print(f"Promedio obtenido: {promedio}")
                print(f"Promedio mínimo requerido: {promedio_minimo}")
                print("Razón: El promedio no cumple con el mínimo requerido.")

        else:
            print("\nRECHAZADO")
            print("Razón: El estudiante debe tener 17 años o más.")

    else:
        print("\nERROR")
        print("La clave de carrera no es valida.")
        print("Debes ingresar una clave entre 1 y 4.")

except ValueError:
    print("\nERROR: Debes ingresar valores numericos validos.")
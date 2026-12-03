import random

# 1. Crear la lista inicial de alumnos
alumnos = [
    "Ana",
    "Carlos",
    "María",
    "José",
    "Luis",
    "Sofía",
    "Pedro",
    "Daniela"
]

# 2. Crear una lista vacía para los alumnos que ya pasaron
ALUMNOS_PASADOS = []

# 3. Seleccionar un alumno al azar
alumno_actual = random.choice(alumnos)

# 4. Mostrar el alumno seleccionado
print("Alumno seleccionado:", alumno_actual)

# 5. Agregar al alumno a la lista de alumnos pasados
ALUMNOS_PASADOS.append(alumno_actual)

# 6. Eliminar al alumno de la lista original
alumnos.remove(alumno_actual)

# 7. Mostrar las listas actualizadas
print("\n RESULTADO FINAL ")
print("Alumnos pendientes:", alumnos)
print("Alumnos pasados:", ALUMNOS_PASADOS)
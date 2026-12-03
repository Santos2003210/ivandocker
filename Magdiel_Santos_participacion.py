
import random



# Lista de alumnos disponibles
alumnos = [
    "ALVARADO RAMIREZ BRYAN MANUEL",
    "CANIZALES PALAFOX ALAN SAMUEL",
    "CHACON VILLEGAS ULISES GAMALIEL",
    "CORONA PACHECO BENJAMIN",
    "DELGADO QUIÑONEZ DANIEL",
    "FLORES MARCOS DANIEL",
    "GARCIA MENDOZA CARLOS EDUAN",
    "GONZALEZ SAUCEDO DIEGO IVAN",
    "GUILLEN VAZQUEZ ANGEL DE JESUS",
    "GUILLEN VAZQUEZ IRIS GUADALUPE",
    "HIGUERA GONZALES BRANDON ELIAS",
    "LARIOS RINCON FERNANDO ALEXIS",
    "LEMUS MARTINEZ FERNANDO DE JESUS",
    "LUCEMA ANGULO LUNA LIZETH",
    "MARQUEZ LIZARRAGA RENE",
    "MATA SALAZAR NELLY JHOANA",
    "MENDOZA ROMAY JOSE RICARDO",
    "MOLLINEDO GAMEZ EVER",
    "MONDRAGON ESCOBAR ANGEL",
    "MONZON DE LEON JOSE IGNACIO",
    "NAVARRO AVILA CHRISTIAN GAEL",
    "PASILLAS LIZARRAGA GERMAN",
    "PEREZ MORALES DANIEL JEREMIAS",
    "RANGEL PEREZ SAMUEL",
    "RODRIGUEZ CONTRERAS ANGELA JOSELINE",
    "RODRIGUEZ CONTRERAS JESHUA FERNANDO",
    "RUEDA GIL JOSE IVAN",
    "SANTOS MONTIEL MAGDIEL IVAN",
    "SOTO RUBIO LUIS ALBERTO",
    "VELAZQUEZ FLORES NIMSI JEHIELI"
]

# Lista vacia para guardar a los alumnos que ya pasaron
ALUMNOS_PASADOS = []

# Verificar que haya alumnos disponibles
if len(alumnos) > 0:

    # Seleccionar un alumno aleatoriamente
    alumno_actual = random.choice(alumnos)

    # Mostrar al alumno seleccionado
    print("Alumno seleccionado:", alumno_actual)

    # Guardar al alumno en la lista de participantes
    ALUMNOS_PASADOS.append(alumno_actual)

    # Eliminar al alumno de la lista original
    alumnos.remove(alumno_actual)

    # Mostrar las listas actualizadas
    print("\nALUMNOS QUE YA PASARON:")
    print(ALUMNOS_PASADOS)

    print("\nALUMNOS QUE FALTAN POR PASAR:")
    print(alumnos)

else:
    print("No hay alumnos disponibles para seleccionar.")

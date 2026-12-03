#Librerias de pygame y de creacion de numero random
import pygame
import random

pygame.init()
#Creacion de la Ventana y el titulo  mostrado
ventana = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Adivina el numero")

#Descripcion del tipo y tamaño utilizado de letra
fuente = pygame.font.SysFont(None, 35)

# Genera un número aleatorio entre 1 y 20, mensaje mostrado en ventanas y incializacion de las variables.
# Tambien mostrando para que el luego este abierto en todo momento.
numero = random.randint(1, 20)
respuesta = ""
mensaje = "Adivina un numero del 1 al 20"
ejecutando = True

# Bucle principal del codigo con las condicones for y if 

while ejecutando:
     # Detectar los eventos
    for evento in pygame.event.get():
        # Comprueba si el jugador cierra la ventana
        if evento.type == pygame.QUIT:
            ejecutando = False
        # Detecta las teclas presionadas
        if evento.type == pygame.KEYDOWN:
            # Si presiona ENTER, comprueba el número escrito
            if evento.key == pygame.K_RETURN:
                # Verifica que la respuesta contenga solamente dígitos
                if respuesta.isdigit():
                    # Convierte el texto escrito en un número entero
                    intento = int(respuesta)
                    # Condiciones Si el intento es mayor que el número secreto oh si es menor que el secreto, con el mensaje de aceptacion en caso de acertar y el permitir otro intento.
                    if intento > numero:
                        mensaje = "El numero es menor"
                    elif intento < numero:
                        mensaje = "El numero es mayor"
                    else:
                        mensaje = "¡Felicidades! Acertaste"

                    respuesta = ""
            # Si presiona RETROCESO, borra el último carácter
            elif evento.key == pygame.K_BACKSPACE:
                respuesta = respuesta[:-1]
            # Si presiona una tecla numérica, agrega el dígito escrito
            elif evento.unicode.isdigit():
                respuesta += evento.unicode
    # Dibujar la  ventana y los mensajes principales y las posiciones del mensaje mostrados.
    ventana.fill((255, 255, 255))

    texto = fuente.render(mensaje, True, (0, 0, 0))
    ventana.blit(texto, (50, 100))

    texto = fuente.render("Tu numero: " + respuesta, True, (0, 0, 255))
    ventana.blit(texto, (50, 180))
    
    # Actualiza la ventana para mostrar los cambios en pantalla
    pygame.display.flip()

pygame.quit()

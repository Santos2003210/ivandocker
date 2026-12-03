
import pygame
import random

pygame.init()

ventana = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Adivina el numero")

fuente = pygame.font.SysFont(None, 35)

numero = random.randint(1, 20)
respuesta = ""
mensaje = "Adivina un numero del 1 al 20"
ejecutando = True

while ejecutando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_RETURN:
                if respuesta.isdigit():
                    intento = int(respuesta)

                    if intento > numero:
                        mensaje = "El numero es menor"
                    elif intento < numero:
                        mensaje = "El numero es mayor"
                    else:
                        mensaje = "¡Felicidades! Acertaste"

                    respuesta = ""

            elif evento.key == pygame.K_BACKSPACE:
                respuesta = respuesta[:-1]

            elif evento.unicode.isdigit():
                respuesta += evento.unicode

    ventana.fill((255, 255, 255))

    texto = fuente.render(mensaje, True, (0, 0, 0))
    ventana.blit(texto, (50, 100))

    texto = fuente.render("Tu numero: " + respuesta, True, (0, 0, 255))
    ventana.blit(texto, (50, 180))

    pygame.display.flip()

pygame.quit()

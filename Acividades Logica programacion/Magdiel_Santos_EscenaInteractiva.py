
import pygame

pygame.init()
# Crear la ventana
ventana = pygame.display.set_mode((600, 400))
pygame.display.set_caption("El personaje y la meta")

# Definir los colores
BLANCO = (255, 255, 255)
AZUL = (0, 100, 255)
VERDE = (0, 200, 0)
NEGRO = (0, 0, 0)

# Definir el personaje en forma de un rectangulo
jugador = pygame.Rect(50, 50, 40, 40)
velocidad = 1

# Definir la meta en forma un circulo
meta = pygame.Rect(500, 300, 40, 40)
# Preparar el texto
fuente = pygame.font.SysFont(None, 35)
ganaste = False
ejecutando = True

# Bucle principal del juego usando los ciclos for y if
while ejecutando:
    # Leer eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
    # Mover el personaje con las teclas nada mas de la computadora
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        jugador.x -= velocidad
    if teclas[pygame.K_RIGHT]:
        jugador.x += velocidad
    if teclas[pygame.K_UP]:
        jugador.y -= velocidad
    if teclas[pygame.K_DOWN]:
        jugador.y += velocidad
    # Evitar que salga de la ventana
    jugador.clamp_ip(ventana.get_rect())
    # Detectar la colision
    if jugador.colliderect(meta):
        ganaste = True
    # Dibujar el fondo
    ventana.fill(BLANCO)
    # Dibujar el personaje
    pygame.draw.rect(ventana, AZUL, jugador)

    # Dibujar la meta
    pygame.draw.circle(ventana, VERDE, meta.center, 20)

    # Mostrar felicitacion
    if ganaste:
        texto = fuente.render(
            "¡Felicidades! Llegaste a la meta",
            True,
            NEGRO
        )
        ventana.blit(texto, (50, 180))
    # Actualizar la pantalla
    pygame.display.flip()
# Cerrar Pygame
pygame.quit()

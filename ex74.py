import pygame
import sys

pygame.init()

amplada = 800
alcada = 600

pantalla = pygame.display.set_mode((amplada, alcada))
pygame.display.set_caption("Arkanoid")

rellotge = pygame.time.Clock()

raqueta = pygame.Rect(350, 550, 100, 15)
pilota = pygame.Rect(390, 300, 20, 20)

velocitat_x = 4
velocitat_y = 4
velocitat_raqueta = 6

maons = []

for fila in range(5):
    for columna in range(10):
        maons.append(pygame.Rect(30 + columna * 74, 40 + fila * 30, 65, 20))

comencat = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                comencat = True

    tecles = pygame.key.get_pressed()

    if tecles[pygame.K_LEFT] and raqueta.left > 0:
        raqueta.x -= velocitat_raqueta

    if tecles[pygame.K_RIGHT] and raqueta.right < amplada:
        raqueta.x += velocitat_raqueta

    if comencat:
        pilota.x += velocitat_x
        pilota.y += velocitat_y

        if pilota.left <= 0 or pilota.right >= amplada:
            velocitat_x *= -1

        if pilota.top <= 0:
            velocitat_y *= -1

        if pilota.colliderect(raqueta):
            velocitat_y = -abs(velocitat_y)

        for maó in maons[:]:
            if pilota.colliderect(maó):
                maons.remove(maó)
                velocitat_y *= -1
                break

        if pilota.bottom >= alcada:
            comencat = False
            pilota.center = (400, 300)

    pantalla.fill((0, 0, 0))

    pygame.draw.rect(pantalla, (255, 255, 255), raqueta)
    pygame.draw.ellipse(pantalla, (255, 255, 255), pilota)

    for maó in maons:
        pygame.draw.rect(pantalla, (200, 50, 50), maó)

    pygame.display.flip()
    rellotge.tick(60)
import pygame

# Pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
caption = pygame.display.set_caption("Pythopoly")
clock = pygame.time.Clock()
running = True
dt = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    pygame.display.flip()

    clock.tick(60)

print("Hello, World!")
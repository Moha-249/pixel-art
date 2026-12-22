import random
import pygame

IMAGE = "photo.jpg"
NAME = ""
COLUMNS = 80      # more = finer detail
SECONDS = 6

pygame.init()
img = pygame.image.load(IMAGE)
rows = round(COLUMNS * img.get_height() / img.get_width())
size = max(1, min(600 // COLUMNS, 580 // rows))
small = pygame.transform.smoothscale(img, (COLUMNS, rows))

w, h = COLUMNS * size, rows * size
screen = pygame.display.set_mode((w, h + 80))
pygame.display.set_caption(NAME)
font = pygame.font.SysFont("segoescript", 40, bold=True)
clock = pygame.time.Clock()

pixels = [(x, y) for y in range(rows) for x in range(COLUMNS)]
random.shuffle(pixels)
per_frame = len(pixels) // (SECONDS * 30) + 1
screen.fill((8, 9, 17))
index = 0
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for x, y in pixels[index:index + per_frame]:
        pygame.draw.rect(screen, small.get_at((x, y)),
                         (x * size, y * size, max(1, size - 1), max(1, size - 1)))
    index += per_frame

    if index >= len(pixels):
        text = font.render(NAME, True, (255, 140, 185))
        screen.blit(text, text.get_rect(center=(w // 2, h + 40)))

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
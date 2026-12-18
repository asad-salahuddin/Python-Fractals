import random

import pygame


def main():
    pygame.init()
    screen = pygame.display.set_mode((1000, 1000))
    clock = pygame.time.Clock()

    pygame.draw.line(screen, (255, 0, 0), (500, 100), (846, 700), 1)
    pygame.draw.line(screen, (255, 0, 0), (154, 700), (846, 700), 1)
    pygame.draw.line(screen, (255, 0, 0), (500, 100), (154, 700), 1)

    x, y = 500, 100
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        # Keep the last point between frames so the walk is continuous.
        for _ in range(10000):
            choice = random.randint(0, 2)
            if choice == 0:
                x = (x + 500) / 2
                y = (y + 100) / 2
            elif choice == 1:
                x = (x + 154) / 2
                y = (y + 700) / 2
            else:
                x = (x + 846) / 2
                y = (y + 700) / 2
            pygame.draw.circle(screen, (0, 255, 0), (int(x), int(y)), 1)

        clock.tick(60)
        pygame.display.flip()


if __name__ == "__main__":
    main()

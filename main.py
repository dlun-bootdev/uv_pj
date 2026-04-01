import pygame
import constants
from logger import log_state
import player


def main():
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0



    # make groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    player.Player.containers = (updatable, drawable)

    # make player
    x = constants.SCREEN_WIDTH / 2
    y = constants.SCREEN_HEIGHT /2
    player1 = player.Player(x, y)

    # run
    running = True
    while running :
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for draw in drawable:
            draw.draw(screen)
        
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        # print(dt)




if __name__ == "__main__":
    main()

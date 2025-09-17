import pygame
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

clock = pygame.time.Clock()
dt = 0

updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()
asteroid = pygame.sprite.Group()
shot = pygame.sprite.Group()

Player.containers = (updatable, drawable)
Asteroid.containers = (asteroid, updatable, drawable)
Shot.containers = (shot, updatable, drawable)
AsteroidField.containers = (updatable)
asteroid_field = AsteroidField()

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player_one = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:

        dt = clock.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill((0, 0, 0))
        updatable.update(dt)

        for group_item in asteroid:
            if group_item.check_collision(player_one):
                print("Game Over!")
                sys.exit()
            for bullet in shot:
                if group_item.check_collision(bullet):
                    group_item.split()
                    bullet.kill()
            


        for group_item in drawable:
            group_item.draw(screen)
        pygame.display.flip()


if __name__ == "__main__":
    main()

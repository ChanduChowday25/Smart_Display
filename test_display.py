import pygame
import time

pygame.init()
screen = pygame.display.set_mode((800, 480))
pygame.display.set_caption("Test Screen")

screen.fill((0, 0, 255))  # Blue screen
pygame.display.update()

time.sleep(5)

pygame.quit()

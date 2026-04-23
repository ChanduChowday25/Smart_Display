import pygame
import os
import time

# Init pygame
pygame.init()

# Fullscreen display
screen = pygame.display.set_mode((800, 480))
pygame.display.set_caption("Slideshow")

# Image folder
image_folder = "images"

# Load images
images = [img for img in os.listdir(image_folder) if img.endswith(".jpg")]

while True:
    for img_name in images:
        path = os.path.join(image_folder, img_name)

        img = pygame.image.load(path)
        img = pygame.transform.scale(img, (800, 480))

        screen.blit(img, (0, 0))
        pygame.display.update()

        time.sleep(2)  # 2 sec delay

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

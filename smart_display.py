import pygame
import os
import time
import datetime
import BlynkLib
import requests

# ---------------- BLYNK ----------------
BLYNK_AUTH = "YOUR_BLYNK_TOKEN"
blynk = BlynkLib.Blynk(BLYNK_AUTH)

display_running = False

@blynk.on("V0")
def control_display(value):
    global display_running
    print("Received:", value)

    if int(value[0]) == 1:
        print("Display ON")
        display_running = True
    else:
        print("Display OFF")
        display_running = False


# ---------------- WEATHER ----------------
API_KEY = "YOUR_API_KEY"   # 🔥 REPLACE THIS
CITY = "Chennai"

def get_weather():
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
        response = requests.get(url).json()

        temp = response["main"]["temp"]
        weather = response["weather"][0]["main"]

        return f"{temp}°C {weather}"
    except:
        return "Weather Error"


weather_text = "Loading..."
last_weather_update = 0


# ---------------- PYGAME ----------------
pygame.init()
screen = pygame.display.set_mode((800, 480))
pygame.display.set_caption("Smart Display")

font = pygame.font.SysFont("Arial", 30)

# Load images once
image_folder = "images"
image_files = [img for img in os.listdir(image_folder) if img.endswith(".jpg")]

images = []
for file in image_files:
    path = os.path.join(image_folder, file)
    img = pygame.image.load(path)
    img = pygame.transform.scale(img, (800, 480))
    images.append(img)

index = 0
last_switch = time.time()


# ---------------- LOOP ----------------
while True:
    blynk.run()

    # -------- WEATHER UPDATE --------
    if time.time() - last_weather_update > 600:
        weather_text = get_weather()
        last_weather_update = time.time()

    # -------- EXIT --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    if display_running and len(images) > 0:
        screen.blit(images[index], (0, 0))

        # -------- TIME & DATE --------
        now = datetime.datetime.now()
        date_text = now.strftime("%d-%m-%Y")
        time_text = now.strftime("%H:%M:%S")

        date_surface = font.render(date_text, True, (255, 255, 255))
        time_surface = font.render(time_text, True, (255, 255, 255))
        weather_surface = font.render(weather_text, True, (255, 255, 255))

        screen.blit(date_surface, (10, 10))
        screen.blit(time_surface, (10, 50))
        screen.blit(weather_surface, (10, 90))

        pygame.display.update()

        # -------- IMAGE CHANGE --------
        if time.time() - last_switch > 2:
            index = (index + 1) % len(images)
            last_switch = time.time()

    else:
        screen.fill((0, 0, 0))
        pygame.display.update()

import blynklib
import time

# Your Auth Token
BLYNK_AUTH = "K2X0hlq2VO7940oGds6ZRJE5eXirfyBQ"

# Connect to Blynk Cloud (stable config)
blynk = blynklib.Blynk(BLYNK_AUTH, server="blynk.cloud", port=80)

display_running = False

# Handle switch (V0)
@blynk.handle_event('write V0')
def control_display(pin, value):
    global display_running
    if int(value[0]) == 1:
        print("Display ON")
        display_running = True
    else:
        print("Display OFF")
        display_running = False

print("Connecting to Blynk...")

while True:
    try:
        blynk.run()

        if display_running:
            print("Running display...")
        else:
            print("Stopped")

        time.sleep(1)

    except Exception as e:
        print("Error:", e)
        time.sleep(2)

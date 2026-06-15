from evdev import InputDevice, ecodes
import subprocess
import re



def get_volume():

    result = subprocess.check_output(
        ["pactl", "get-sink-volume", "@DEFAULT_SINK@"],
        text=True
    )

    match = re.search(r'(\d+)%', result)

    if match:
        return int(match.group(1))

    return 0

def brightness_up():
    subprocess.run(
        ["brightnessctl", "set", "+5%"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    subprocess.run(
        ["swayosd-client", "--brightness", "raise"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )


def brightness_down():
    subprocess.run(
        ["brightnessctl", "set", "5%-"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    subprocess.run(
        ["swayosd-client", "--brightness", "lower"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    

device = InputDevice('/dev/input/event6')

gesture_mode = None
touch_active = False

start_x = None
last_y = None

accumulated = 0

print("Listening...")

for event in device.read_loop():

    if event.type != ecodes.EV_ABS and event.type != ecodes.EV_KEY:
        continue

    # Touch Start
    if event.type == ecodes.EV_KEY and event.code == 330:

        if event.value == 1:

            try:
                with open("/tmp/gesture_mode") as f:
                    enabled = f.read().strip() == "1"
    
                if not enabled:
                    continue
    
            except:
                continue
        
            touch_active = True
            gesture_mode = None
            accumulated = 0
            start_x = None
            last_y = None

        elif event.value == 0:

            touch_active = False
            gesture_mode = None
            accumulated = 0

            print("Touch End")

        continue

    if not touch_active:
        continue

    if event.type == ecodes.EV_ABS:

        if event.code == ecodes.ABS_MT_POSITION_X:

            x = event.value

            # First X determines mode
            if start_x is None:

                start_x = x

                if start_x < 180:
                    gesture_mode = "brightness"
                    print("Brightness Mode")

                elif start_x > 1250:
                    gesture_mode = "volume"
                    print("Volume Mode")

                else:
                    gesture_mode = "normal"

        elif event.code == ecodes.ABS_MT_POSITION_Y:

            y = event.value

            if last_y is not None:

                dy = last_y - y
                accumulated += dy

                if gesture_mode == "brightness":

                    if accumulated > 20:
                        brightness_up()
                        accumulated = 0

                    elif accumulated < -20:
                        brightness_down()
                        accumulated = 0

                elif gesture_mode == "volume":

                    if accumulated > 20:

                        current = get_volume()
                    
                        if current < 100:
                    
                            subprocess.run([
                                "pactl",
                                "set-sink-volume",
                                "@DEFAULT_SINK@",
                                "+2%"
                            ])

                            subprocess.run([
                                "swayosd-client",
                                "--output-volume",
                                "raise"
                            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    
                        accumulated = 0

                    elif accumulated < -20:

                        current = get_volume()
                    
                        if current > 0:
                    
                            subprocess.run([
                                "pactl",
                                "set-sink-volume",
                                "@DEFAULT_SINK@",
                                "-2%"
                            ])
                            subprocess.run([
                                "swayosd-client",
                                "--output-volume",
                                "lower"
                            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    
                        accumulated = 0

            last_y = y

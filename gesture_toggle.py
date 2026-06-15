import subprocess

state = False
with open("/tmp/gesture_mode", "w") as f:
    f.write("0")
print("Gesture Toggle Daemon Running")

proc = subprocess.Popen(
    ["libinput", "debug-events"],
    stdout=subprocess.PIPE,
    text=True
)

for line in proc.stdout:

    if "GESTURE_HOLD_END" in line and "\t4" in line:

        state = not state

        with open("/tmp/gesture_mode", "w") as f:
            f.write("1" if state else "0")

        if state:

            subprocess.run([
                "notify-send",
                "Gesture Mode",
                "ON"
            ])

            print("ON")

        else:

            subprocess.run([
                "notify-send",
                "Gesture Mode",
                "OFF"
            ])

            print("OFF")

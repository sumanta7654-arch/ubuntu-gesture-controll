# Ubuntu Gesture Controller

A custom touchpad gesture controller for Ubuntu Wayland that provides edge-based brightness and volume control with on-screen display (OSD) feedback.

# Features

- 4-finger hold to enable/disable gesture mode
- Left edge swipe controls screen brightness
- Right edge swipe controls system volume
- On-screen display (OSD) for volume and brightness changes
- Automatic startup on login
- Gesture mode disabled by default after boot
- Designed for GNOME Wayland sessions
- Lightweight background daemons with minimal CPU usage

# Demo

# Gesture Controls

| Gesture               | Action                     |
| --------------------- | -------------------------- |
| 4 Finger Hold         | Toggle Gesture Mode ON/OFF |
| Left Edge Swipe Up    | Increase Brightness        |
| Left Edge Swipe Down  | Decrease Brightness        |
| Right Edge Swipe Up   | Increase Volume            |
| Right Edge Swipe Down | Decrease Volume            |

# Requirements

- Ubuntu (Wayland Session)
- Python 3
- GNOME Desktop Environment

# Dependencies

```bash
sudo apt install \
    python3-evdev \
    brightnessctl \
    pulseaudio-utils \
    libinput-tools \
    swayosd
```

## Project Structure

```text
gesture-controller/
├── gesture_toggle.py
├── gesture_test.py
├── README.md
```

# gesture_toggle.py

Responsible for:

- Detecting 4-finger hold gestures
- Toggling gesture mode ON/OFF
- Managing gesture state
- Showing notifications

# gesture_test.py

Responsible for:

- Reading touchpad events
- Detecting edge swipes
- Controlling brightness
- Controlling volume
- Displaying OSD feedback

# Installation

Clone the repository:

```bash
git clone https://github.com/sumanta7654-arch/ubuntu-gesture-controll.git
cd ubuntu-gesture-controll
```

Run the scripts:

```bash
python3 gesture_toggle.py
python3 gesture_test.py
```

# Auto Start

Add both scripts to GNOME autostart so they launch automatically after login.

# Tested On

- Ubuntu 26.04 (Wayland)
- GNOME 50
- Lenovo ThinkBook 16 G7

# Future Improvements

- Fullscreen-aware gesture activation
- Media playback controls
- Custom animated GTK OSD
- Application-specific gesture profiles
- Gesture configuration GUI

# Why This Project?

This project was built to bring Lenovo-style touchpad gestures to Ubuntu Wayland while remaining lightweight, customizable, and fully open source.



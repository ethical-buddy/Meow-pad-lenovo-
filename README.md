# 🐱 MeowPoint: ThinkPad TrackPoint Sonic Feedback

A chaotic Linux utility for ThinkPad enthusiasts that triggers a sound effect (meow, moan, or whatever you fancy) every time the red TrackPoint "nub" is moved.

Designed specifically for **Arch Linux** but compatible with any distro using `evdev`.

---

## 🛠 Prerequisites

Before running the script, ensure you have the following installed:

* **Python 3.x**
* **evdev**: For reading raw input events.
* **mpv**: For lightweight, CLI-based audio playback.

```bash
sudo pacman -S python-evdev mpv

🚀 Setup
1. Identify your TrackPoint

The script defaults to /dev/input/event14. To verify your device ID, run:
Bash

sudo evtest

Look for TPPS/2 Elan TrackPoint or IBM TrackPoint. If your ID is different (e.g., /dev/input/event3), update the DEVICE_PATH in the script.
2. Permissions

Accessing raw input devices requires membership in the input group.
Bash

sudo usermod -aG input $USER

Note: You must log out and back in for this change to take effect.

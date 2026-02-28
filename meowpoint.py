import evdev
from evdev import ecodes
import subprocess
import time
import os

# --- Configuration ---
DEVICE_PATH = '/dev/input/event14'
# Using absolute path to avoid "File Not Found" errors in background
SOUND_FILE = '/home/suryansh/essentialbuilds/meow/TunePocket-Girl-Pleasure-Moan-Muted-6-Preview.mp3'
COOLDOWN = 0.5  # Seconds between sounds
# ---------------------

def play_sound():
    # FIX: Changed STNULL to DEVNULL
    subprocess.Popen(['mpv', '--no-video', SOUND_FILE], 
                     stdout=subprocess.DEVNULL, 
                     stderr=subprocess.DEVNULL)

def main():
    if not os.path.exists(SOUND_FILE):
        print(f"Error: Sound file not found at {SOUND_FILE}")
        return

    try:
        device = evdev.InputDevice(DEVICE_PATH)
        print(f"Monitoring {device.name}...")
        
        last_play_time = 0

        for event in device.read_loop():
            # Check for Relative movement (TrackPoint)
            if event.type == ecodes.EV_REL:
                current_time = time.time()
                
                if current_time - last_play_time > COOLDOWN:
                    play_sound()
                    last_play_time = current_time

    except PermissionError:
        print("Error: Run with 'sudo' or add yourself to the 'input' group.")
    except FileNotFoundError:
        print(f"Error: Device {DEVICE_PATH} not found.")
    except KeyboardInterrupt:
        print("\nStopping the chaos.")

if __name__ == "__main__":
    main()

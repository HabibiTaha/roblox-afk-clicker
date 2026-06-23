# Roblox AFK Clicker
Hey there!
Welcome to the Roblox AFK Clicker! This is a simple, lightweight AFK interactive clicker for Roblox. It detects and clicks specific popups on your screen while you are away grinding.

To use it for yourself, simply replace the `purple_button.png` image with a cropped screenshot of the button/popup you want to click.

## Tech Stack
* Python
* PyAutoGUI (for screen recognition)
* PyDirectInput (for hardware-level mouse movements and clicks)

## Instructions

### 1. Install dependencies
Before running the script, make sure to install the required libraries:
```bash
pip install pyautogui pydirectinput opencv-python
```
> **Note:** `opencv-python` is required for PyAutoGUI to support the `confidence` matching parameter.

### 2. Configure the Image
Replace `purple_button.png` with a cropped screenshot of the button or popup you want the script to click. Ensure the filename matches the one in the code, or update the script to match your filename.

### 3. Run the script
Run the script using Python:
```bash
python afk_clicker.py
```

### 4. How to Stop
If you need to stop the script, quickly move your mouse to any of the four corners of your screen. This will trigger the built-in fail-safe and stop execution immediately.

import pyautogui
import pydirectinput  # The new hardware-level input library
import time

# Failsafes for both libraries
pyautogui.FAILSAFE = True
pydirectinput.FAILSAFE = True

# Your correct region coordinates
SEARCH_REGION = (2313, 2034, 1250, 110) 

print("Starting AFK clicker in 3 seconds...")
print("To stop the script, quickly move your mouse to any corner of your monitor.")
time.sleep(3)

while True:
    try:
        # 1. THE EYES: Use PyAutoGUI to find the button
        button_location = pyautogui.locateOnScreen(
            'purple_button.png', 
            # region=SEARCH_REGION,  <-- Comment this out for a moment
            confidence=0.6
        )

        if button_location is not None:
            button_point = pyautogui.center(button_location)
            
            # Wait for any pop-up animations
            time.sleep(0.4)
            
            # 2. THE HANDS: Use PyDirectInput to move the mouse at the hardware level
            pydirectinput.moveTo(button_point.x, button_point.y)
            
            # Now that it's a "hardware" move, the game should instantly register the hover state
            time.sleep(0.2)
            
            # Hardware-level click
            pydirectinput.mouseDown()
            time.sleep(0.1) 
            pydirectinput.mouseUp()
            
            print(f"Clicked x2 popup at {button_point.x}, {button_point.y}")
            
            # Move the mouse away slightly to clear the hover state
            pydirectinput.moveRel(50, 0) 
            
            time.sleep(0.5)
            
    except pyautogui.ImageNotFoundException:
        pass
        
    time.sleep(0.1)
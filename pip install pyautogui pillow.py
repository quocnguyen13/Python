import pyautogui
import time
from PIL import Image
import sys

# --- CONFIGURATION ---
TOTAL_PAGES = 50        # Update this to the exact number of pages in your book
TURN_DELAY = 1.0        # Seconds to wait for ADE to render the next page
OUTPUT_PDF = "ade_book_capture.pdf"

# Optional: Set a specific capture region (x, y, width, height) to crop out your desktop/taskbar.
# If set to None, it captures your entire primary monitor.
# Example: CAPTURE_REGION = (200, 150, 800, 1000)
CAPTURE_REGION = None 

def main():
    print("⚠️  Starting in 5 seconds...")
    print("Quickly switch to your Adobe Digital Editions window and make it fullscreen.")
    print("FAILSAFE: Slam your mouse cursor to any of the 4 corners of your screen to abort.")
    
    time.sleep(5)
    print("Starting capture...")

    images = []

    try:
        for page in range(TOTAL_PAGES):
            print(f"Capturing page {page + 1} of {TOTAL_PAGES}...")
            
            # 1. Take the screenshot
            if CAPTURE_REGION:
                screenshot = pyautogui.screenshot(region=CAPTURE_REGION)
            else:
                screenshot = pyautogui.screenshot()
                
            # Convert to RGB (Pillow requires this to save as PDF)
            screenshot = screenshot.convert('RGB')
            images.append(screenshot)

            # 2. Turn the page
            # The 'right' arrow key generally turns the page in ADE. 
            # You can change this to 'pagedown' or 'space' if ADE behaves differently on your setup.
            pyautogui.press('right')
            
            # 3. Wait for the page to load
            time.sleep(TURN_DELAY)

    except pyautogui.FailSafeException:
        print("\n[!] Script aborted by user (Failsafe triggered).")
        sys.exit()

    # 4. Compile and Save
    if images:
        print(f"\nCompiling {len(images)} images into PDF. This might take a moment...")
        # Save the first image, and append the rest of the list to it
        images[0].save(
            OUTPUT_PDF, 
            save_all=True, 
            append_images=images[1:]
        )
        print(f"Success! Saved as {OUTPUT_PDF}")

if __name__ == "__main__":
    main()
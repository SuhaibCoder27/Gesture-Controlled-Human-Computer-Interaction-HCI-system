import pyautogui
import numpy as np

# Automatically get screen size
screen_w, screen_h = pyautogui.size()

def map_to_screen(x, y, frame_w, frame_h):
    screen_x = int((x / frame_w) * screen_w)
    screen_y = int((y / frame_h) * screen_h)
    return screen_x, screen_y

def calculate_distance(p1, p2):
    return np.linalg.norm(np.array(p1) - np.array(p2))

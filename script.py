import os
import ctypes

# Ordner, in dem script.py liegt
here = os.path.dirname(os.path.abspath(__file__))

# Bild im gleichen Ordner
image_path = os.path.join(here, "test.jpg")

if not os.path.exists(image_path):
    raise FileNotFoundError(f"Bild nicht gefunden: {image_path}")

# Wallpaper setzen
ctypes.windll.user32.SystemParametersInfoW(
    20, 0, image_path, 3
)

print("Wallpaper gesetzt:", image_path)

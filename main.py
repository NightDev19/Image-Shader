
from Helpers.shader import *
IMAGE_PATH = "Images/sample.webp"

SOURCE_COLORS = [
    "BLANCHEDALMOND",
    "AZURE",
    "PURPLE",
    "BLACK"
]

INTERPOLATION_COUNT = 3
VIEW_SCALE = 0.5


SAVE_IMAGE = True
SAVE_NAME = "Purple Stone"


SOURCE_COLORS = prepare_source_colors(SOURCE_COLORS)

if not SAVE_IMAGE:
    sample_image = shade_image(
        IMAGE_PATH, INTERPOLATION_COUNT, SOURCE_COLORS, VIEW_SCALE=VIEW_SCALE)
    sample_image.show()
if SAVE_IMAGE:
    print(f"Saving to Generated/{SAVE_NAME}.png")
    final_image = shade_image(
        IMAGE_PATH, INTERPOLATION_COUNT, SOURCE_COLORS, VIEW_SCALE=1)
    final_image.save(f"Generated/{SAVE_NAME}.png", "PNG")

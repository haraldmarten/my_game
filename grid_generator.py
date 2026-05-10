# Makes the main grid
import constants
from block import Block


def generate_grid(main_game, width, height): # width and height by blocks not pixels
    if width <= constants.SCREEN_WIDTH / 100 and height <= constants.SCREEN_HEIGHT / 100:
        

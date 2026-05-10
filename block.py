import pygame

from constants import *

class Block:
    """The Block class represents a block in the game for the grid."""
    def __init__(self,main_game, unique_code, width, height, x=0, y=0):
        self.game = main_game
        self.width = width
        self.height = height
        self.x = x
        self.y = y
        self.occupied = False
        self.building_on_it = None
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.unique_code = unique_code
        self.color = OG_BLOCK_COLOR

    def draw(self):
        """Draws the block to the screen."""
        pygame.draw.rect(self.game.screen, self.color, self.rect)

    def check_click(self, event):
        if self.rect.collidepoint(event.pos):
            print(f"CLICKED {self.unique_code}")

    def check_hover(self, event):
        if self.rect.collidepoint(event.pos):
            return True
        else:
            return False



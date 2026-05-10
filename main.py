import pygame
from constants import *
from block import Block

class CityFrenzy:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.running = False

        self.block1 = Block(self,1, BLOCK_WIDTH, BLOCK_HEIGHT, 10, 10)
        self.block2 = Block(self,2, BLOCK_WIDTH, BLOCK_HEIGHT, 405, 10)
        self.block3 = Block(self,3, BLOCK_WIDTH, BLOCK_HEIGHT, 10, 405)
        self.block4 = Block(self,4, BLOCK_WIDTH, BLOCK_HEIGHT, 405, 405)
        self.blocks = [self.block1, self.block2, self.block3, self.block4]

    def main(self):
        self.running = True
        while self.running:
            self._check_events()
            self._update_screen()
        pygame.quit()

    def _update_screen(self):
        self.screen.fill((128, 128, 128))
        self.block1.draw()
        self.block2.draw()
        self.block3.draw()
        self.block4.draw()
        pygame.display.update()

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                self.block1.check_click(event)
                self.block2.check_click(event)
                self.block3.check_click(event)
                self.block4.check_click(event)

            if event.type == pygame.MOUSEMOTION:
                for block in self.blocks:
                    if block.check_hover(event):
                        block.color = (240, 240, 240)
                    else:
                        block.color = OG_BLOCK_COLOR




if __name__ == "__main__":
    my_first_game = CityFrenzy()
    my_first_game.main()
print("hi")


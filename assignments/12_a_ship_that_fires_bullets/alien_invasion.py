import sys 
import pygame
from ship import Ship
class AlienInvasion:
    """Overall class to manage game assets and behavior."""
    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.screen = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption("Alien Invasion")
        self.ship = Ship(self)


    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self.ship.update()
            # Watch for keyboard and mouse events.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    self._check_keydown_events(event)
                    if event.key == pygame.K_RIGHT:
                        self.ship.moving_right = True
                elif event.type == pygame.KEYUP:
                    if event.key == pygame.K_RIGHT:
                        self.ship.moving_right = False
                        # Move the ship to the right.
                        self.ship.rect.x += 20
                   
                    if event.key == pygame.K_LEFT:
                        self.ship.moving_left = True     
                elif event.type == pygame.KEYUP:
                    if event.key == pygame.K_LEFT:
                        self.ship.moving_left = False  
                    sys.exit()         
              
            # Make the most redrawn screen visible.
            self.screen.fill((230, 230, 230))
            self.ship.blitme()
            pygame.display.flip()


if __name__ == '__main__':
    #make a game instance, and run the game.
    ai = AlienInvasion()
    ai.run_game()
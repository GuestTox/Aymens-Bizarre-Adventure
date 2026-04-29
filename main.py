import pygame, esper
from components.components import Position, Velocity, Sprite, Animated, PlayerTag
from components.processors import MovementProcessor, RenderProcessor, InputProcessor
from components.resource import ResourceManager

class ABA_Engine:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("ABA Engine")
        self.clock = pygame.time.Clock()
        self.running = True
        self.res_manager = ResourceManager()

        esper.add_processor(MovementProcessor(), priority=2)
        esper.add_processor(RenderProcessor(self.screen), priority=1)
        esper.add_processor(InputProcessor(self.res_manager), priority=0)

        self.aymen = esper.create_entity(
            Position(640, 360),
            Velocity(0, 0),
            Animated(self.res_manager.load_animation("aymen_down"), 0),
            PlayerTag()
        )

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000.0
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.screen.fill((30, 30, 30))
            
            esper.process(dt)
            
            pygame.display.flip()

        pygame.quit()

if __name__ == "__main__":
    game = ABA_Engine()
    game.run()
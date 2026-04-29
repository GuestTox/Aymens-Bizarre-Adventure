import esper, pygame, zipfile, io

class Position:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Velocity:
    def __init__(self, dx, dy):
        self.dx = dx
        self.dy = dy

class Sprite:
    def __init__(self, image):
        if isinstance(image, pygame.Surface):
            self.image = image
        if isinstance(image, str):
            self.image_path = image
            self.image = pygame.image.load(image)
        self.rect = self.image.get_rect()
        self.width = self.rect.width
        self.height = self.rect.height

class Animated:
    def __init__(self, frames, animation_speed=0.1):
        self.frames = frames
        self.current_frame = 0
        self.animation_speed = animation_speed
        self.current_state = None

###########################
#          Tags
###########################

class PlayerTag: pass
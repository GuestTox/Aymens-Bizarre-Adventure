import pygame, esper, math
from components.components import Position, Velocity, Sprite, Animated, PlayerTag

class MovementProcessor(esper.Processor):
    def process(self, dt):
        for entity, (position, velocity) in esper.get_components(Position, Velocity):
            position.x += velocity.dx * dt
            position.y += velocity.dy * dt

class RenderProcessor(esper.Processor):
    def __init__(self, screen):
        self.screen = screen

    def process(self, dt):
        for entity, (pos, sprite) in esper.get_components(Position, Sprite):
            self.screen.blit(sprite.image, (pos.x - sprite.width/2, pos.y - sprite.height/2))

        for entity, (pos, anim) in esper.get_components(Position, Animated):
            anim.current_frame += anim.animation_speed * dt
            if anim.current_frame >= len(anim.frames):
                anim.current_frame = 0
            frame = anim.frames[int(anim.current_frame)]
            self.screen.blit(frame, (pos.x - frame.get_width()/2, pos.y - frame.get_height()/2))

class InputProcessor(esper.Processor):
    def __init__(self, res_manager):
        self.res_manager = res_manager

    def process(self, dt):
        keys = pygame.key.get_pressed()
        
        for ent, (vel, anim, tag) in esper.get_components(Velocity, Animated, PlayerTag):
            vel.dx = 0
            vel.dy = 0
            
            # 1. Movement Logic
            moving = False
            if keys[pygame.K_q]:  
                vel.dx = -200
                new_dir = "aymen_left"
                moving = True
            if keys[pygame.K_d]: 
                vel.dx = 200
                new_dir = "aymen_right"
                moving = True
            if keys[pygame.K_z]:    
                vel.dy = -200
                new_dir = "aymen_up"
                moving = True
            if keys[pygame.K_s]:  
                vel.dy = 200
                new_dir = "aymen_down"
                moving = True

            # 2. State Logic
            if not moving:
                if anim.animation_speed != 0:
                    anim.frames = self.res_manager.load_animation("aymen_down")
                    anim.animation_speed = 0
                    anim.current_frame = 0
            else:
                if anim.animation_speed == 0 or anim.current_state != new_dir:
                    anim.frames = self.res_manager.load_animation(new_dir)
                    anim.animation_speed = 7
                    anim.current_state = new_dir

            if vel.dx != 0 and vel.dy != 0:
                hypoth = math.sqrt(vel.dx ** 2 + vel.dy ** 2)
                vel.dx = (vel.dx / hypoth) * 200
                vel.dy = (vel.dy / hypoth) * 200
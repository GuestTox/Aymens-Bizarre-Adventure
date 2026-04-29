import esper, pygame, zipfile, io

class ResourceManager:
    def __init__(self):
        self.images = {}
        self.animations = {}

    def load_image(self, id):
        if id not in self.images:
            self.images[id] = pygame.image.load(f"assets/images/{id}.png")
        return self.images.get(id)
    
    def load_animation(self, id):
        if id not in self.animations:
            animation = []

            path = f"assets/images/{id}.zip"
            with zipfile.ZipFile(path, "r") as zf:
                all_files = zf.namelist()
                animation_files = sorted([f for f in all_files if f.startswith("sprite-1-") and f.endswith('.png')])

                for file_path in animation_files:
                    img_data = zf.read(file_path)
                    img_surface = pygame.image.load(io.BytesIO(img_data)).convert_alpha()
                    animation.append(img_surface)

            self.animations[id] = animation
        return self.animations.get(id)
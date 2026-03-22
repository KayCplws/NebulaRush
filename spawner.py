from asteroid import Asteroid

class Spawner:
    def __init__(self):
        self.timer = 0
        self.interval = 30

    def spawn(self, difficulty, image):
        self.timer += 1

        if self.timer >= max(10, self.interval - difficulty):
            self.timer = 0
            return Asteroid(difficulty, image)

        return None

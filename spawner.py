from asteroid import Asteroid

class Spawner:
    def __init__(self):
        self.timer = 0
        self.interval = 30

    def spawn(self):
        self.timer += 1

        if self.timer >= self.interval:
            self.timer = 0
            return Asteroid()

        return None

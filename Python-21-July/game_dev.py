class Character:
    def __init__(self, name):
        self.name = name

class Hero(Character):
    def __init__(self, name):
        super().__init__(name)

class Villant(Character):
    def __init__(self, name):
        super().__init__(name)

class NPC(Character):
    def __init__(self, name):
        super().__init__(name)
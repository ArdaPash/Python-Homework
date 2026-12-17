class Pet:
    def __init__(self, name, energy=50):
        self.name = name
        self._energy = max(0, min(100, energy))

    @property
    def energy(self):
        return self._energy

    def rest(self):
        self._energy = min(100, self._energy + 20)
        return self._energy

    def play(self):
        self._energy = max(0, self._energy - 15)
        return self._energy


pet1 = Pet("Milo", 95)
pet2 = Pet("Max", 5)

print(pet1.rest())
print(pet2.play())
print(pet1.energy)
print(pet2.energy)
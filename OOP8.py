class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def make_sound(self):
        return "..."


class Dog(Animal):
    def make_sound(self):
        return "Woof"


class Cat(Animal):
    def make_sound(self):
        return "Meow"


class Bird(Animal):
    def make_sound(self):
        return "Chirp"


def sound_report(animals):
    result = []

    for animal in animals:
        result.append(f"{animal.name}: {animal.make_sound()}")

    return result


class Shelter:
    def __init__(self):
        self._animals = []

    def add(self, animal):
        self._animals.append(animal)

    def names(self):
        return [animal.name for animal in self._animals]

    def sounds(self):
        return sound_report(self._animals)

    def remove(self, name):
        for i, animal in enumerate(self._animals):
            if animal.name == name:
                self._animals.pop(i)
                return True

        return False


shelter = Shelter()

shelter.add(Dog("Rex", 3))
shelter.add(Cat("Mia", 2))
shelter.add(Bird("Kiwi", 1))

print(shelter.names())
print(shelter.sounds())

print(shelter.remove("Rex"))
print(shelter.names())
print(shelter.remove("John"))
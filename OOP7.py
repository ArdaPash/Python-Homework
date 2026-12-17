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


animals = [
    Dog("Rex", 3),
    Cat("Mia", 2),
    Bird("Kiwi", 1)
]

print(sound_report(animals))
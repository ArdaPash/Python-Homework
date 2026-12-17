class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        return f"{self.name}, age {self.age}"

    def make_sound(self):
        return "..."


class Dog(Animal):
    def make_sound(self):
        return "Woof"


class Cat(Animal):
    def make_sound(self):
        return "Meow"


class Bird(Animal):
    def __init__(self, name, age, can_fly):
        super().__init__(name, age)
        self.can_fly = can_fly

    def make_sound(self):
        return "Chirp"

    def fly(self):
        if self.can_fly:
            return "Flying"
        else:
            return "Cannot fly"



dog = Dog("Rex", 3)
cat = Cat("Mia", 2)
bird1 = Bird("Kiwi", 2, False)
bird2 = Bird("Rio", 1, True)

print(dog.info())
print(dog.make_sound())

print(cat.info())
print(cat.make_sound())

print(bird1.info())
print(bird1.make_sound())
print(bird1.fly())

print(bird2.fly())
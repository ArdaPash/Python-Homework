class Counter:
    def __init__(self, start=0):
        self.value = start

    def increase(self, step=1):
        self.value += step
        return self.value

    def reset(self):
        self.value = 0


counter1 = Counter(10)
counter2 = Counter()

print(counter1.increase(3))
print(counter2.value)

counter1.reset()
print(counter1.value)
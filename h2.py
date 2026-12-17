class Timer:
    def __init__(self, seconds=0):
        self.seconds = max(0, seconds)

    def tick(self, step=1):
        self.seconds = max(0, self.seconds - step)

    def is_done(self):
        return self.seconds == 0


timer1 = Timer(5)
timer2 = Timer()

timer1.tick()
timer1.tick(2)

print(timer1.seconds)
print(timer1.is_done())

print(timer2.seconds)
print(timer2.is_done())
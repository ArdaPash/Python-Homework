class Ticket:
    total = 0

    def __init__(self, name):
        self.name = name
        Ticket.total += 1

    @classmethod
    def from_text(cls, text):
        return cls(text.strip())

    @staticmethod
    def valid_name(text):
        return bool(text.strip())


ticket1 = Ticket("Arda")
ticket2 = Ticket.from_text(" Mia ")

print(ticket1.name)
print(ticket2.name)
print(Ticket.total)

print(Ticket.valid_name("John"))
print(Ticket.valid_name("   "))
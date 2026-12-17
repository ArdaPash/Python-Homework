class Product:
    def __init__(self, name, price):
        self.name = name
        self._price = max(0, price)

    @property
    def price(self):
        return self._price

    def discount(self, percent):
        if percent < 0 or percent > 100:
            return False

        self._price -= self._price * percent / 100
        return True


product = Product("Laptop", 1000)

print(product.price)
print(product.discount(10))
print(product.price)
print(product.discount(120))
class Car:

    def __init__(self, name, color, price):
        self.name = name
        self.color = color
        self.price = price

    def displayCar(self):
        print("Name:", self.name)
        print("Color:", self.color)
        print("Price:", self.price)


car1 = Car("Benz", "Black", 2000000)

car1.displayCar()

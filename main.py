# 2-m
class Car:
    wheels = 4
    country = "Germany"

    def __init__(self, brand, color, price, speed):
        self.brand = brand
        self.color = color
        self.price = price
        self.speed = speed

    def show_car(self):
        print(f"Brand: {self.brand}")
        print(f"Color: {self.color}")
        print(f"Price: {self.price}")
        print(f"Speed: {self.speed}")
        print(f"Wheels: {Car.wheels}")
        print(f"Country: {Car.country}")

    def change_color(self, new_color):
        self.color = new_color

    def increase_speed(self, km):
        self.speed += km


# 2 ta object yaratish
car1 = Car("BMW", "Black", 50000, 220)
car2 = Car("Audi", "White", 45000, 200)

print("=== Oldingi holat ===")
car1.show_car()

# Rang va tezlikni o‘zgartirish
car1.change_color("Red")
car1.increase_speed(30)

print("\n=== Keyingi holat ===")
car1.show_car()

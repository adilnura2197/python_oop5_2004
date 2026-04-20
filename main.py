class Car:
    def __init__(self, brand, speed=0):
        self.brand = brand
        self.speed = speed

    def accelerate(self, value):
        self.speed += value
        print(f"Tezlik oshdi: {self.speed} km/h")

    def brake(self, value):
        self.speed -= value
        if self.speed < 0:
            self.speed = 0
        print(f"Tezlik: {self.speed} km/h")

    def info(self):
        print(f"Brend: {self.brand}, Tezlik: {self.speed}")


c1 = Car("BMW")
c1.accelerate(50)
c1.brake(20)
c1.info()

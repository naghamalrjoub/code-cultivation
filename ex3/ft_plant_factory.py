class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name.capitalize()
        self.height = float(height)
        self.age = age
        self.set_growth()
        print("Created: ", end='')
        self.show()

    def set_growth(self, growth: float = 0):
        self.growth = growth

    def grow(self, days: int):
        self.height += (days * self.growth)

    def inc_age(self, days: int):
        self.age += days

    def show(self):
        print(self.name, ": ",  sep='', end='')
        print(round(self.height, 2), "cm, ", sep='', end='')
        print(self.age, " days old ",  sep='')


def main():
    print("=== Plant Factory Output ===")
    rose = Plant("rose", 25, 30)
    oak = Plant("oak", 200, 365)
    cactus = Plant("cactus", 5, 90)
    sunflower = Plant("sunflower", 80, 45)
    fern = Plant("fern", 15, 120)


if __name__ == "__main__":
    main()

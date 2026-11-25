class Plant:
    def __init__(self, name, height: float, age):
        self.name = name.capitalize()
        self.height = float(height)
        self.age = age

    def set_growth(self, growth: float):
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
    print("Created: ", end='')
    rose.show()
    oak = Plant("oak", 200, 365)
    print("Created: ", end='')
    oak.show()
    cactus = Plant("cactus", 5, 90)
    print("Created: ", end='')
    cactus.show()
    sunflower = Plant("sunflower", 80, 45)
    print("Created: ", end='')
    sunflower.show()
    fern = Plant("fern", 15, 120)
    print("Created: ", end='')
    fern.show()


if __name__ == "__main__":
    main()

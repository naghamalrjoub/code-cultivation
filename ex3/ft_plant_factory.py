class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name.capitalize()
        self.height = height
        self.age = age
        self.set_growth()
        print("Created: ", end='')

    def set_growth(self, growth: float = 0) -> None:
        self.growth = growth

    def grow(self, days: int) -> None:
        self.height += (days * self.growth)

    def inc_age(self, days: int) -> None:
        self.age += days

    def show(self) -> None:
        print(f"{self.name}: ", end='')
        print(f"{self.height:0.1f}cm, ", end='')
        print(f"{self.age} days old ")


def main() -> None:
    print("=== Plant Factory Output ===")
    rose = Plant("rose", 25, 30)
    rose.show()

    oak = Plant("oak", 200, 365)
    oak.show()

    cactus = Plant("cactus", 5, 90)
    cactus.show()

    sunflower = Plant("sunflower", 80, 45)
    sunflower.show()

    fern = Plant("fern", 15, 120)
    fern.show()


if __name__ == "__main__":
    main()

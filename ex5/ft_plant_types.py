class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name.capitalize()
        self._height: float = height
        self._age: int = age
        self.set_growth()

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height += height

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age += age

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_growth(self, growth: float = 0) -> None:
        self.growth = growth

    def grow(self, days: int) -> None:
        sum = self._height + days * self.growth
        self.set_height(sum)
        sum = self._age + days
        self.age = self.set_age(sum)

    def inc_age(self, days: int) -> None:
        self.grow(days)

    def show(self) -> None:
        print(f"{self.name}: ", end='')
        print(f"{self._height:.1f}cm, ", end='')
        print(f"{self._age} days old ")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.show()
        print(self.name, "has not bloomed yet")

    def show(self) -> None:
        super().show()
        print("Color:", self.color)

    def bloom(self) -> None:
        print("[asking the", self.name, "to bloom]")
        self.show()
        print(self.name, "is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self.show()

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def produce_shade(self) -> None:
        print("[asking the", self.name, "to produce shade]")
        print(f"Tree {self.name} now produces a shade of \
{self._height}cm long and {self.trunk_diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float,
                 age: int, harvest_season: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season.capitalize()
        self.nutritional_value = 0
        self.show()

    def grow(self, days: int) -> None:
        print(f"[make {self.name} grow and age for {days} days]")
        super().grow(days)
        self.nutritional_value += days
        self.show()

    def inc_age(self, days: int) -> None:
        self.grow(days)

    def show(self) -> None:
        super().show()
        print("Harvest season:", self.harvest_season)
        print("Nutritional value:", self.nutritional_value)


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.bloom()
    print("\n=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.produce_shade()
    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5, 10, "April")
    tomato.grow(20)


if __name__ == "__main__":
    main()

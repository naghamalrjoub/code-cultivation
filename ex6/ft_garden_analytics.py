class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name.capitalize()
        self._height: float = height
        self._age: int = age
        self.set_growth()
        self.stats = Plant.Stats()

    class Stats:
        def __init__(self):
            self.grow_calls = 0
            self.show_calls = 0
            self.age_calls = 0

            def show_stats(self):
                print(f"Stats: {self.grow_calls} grow, \
{self.age_calls} age, {self.show_calls} show")

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_growth(self, growth: float = 0) -> None:
        self.growth = growth

    def grow(self, days: int) -> None:
        sum = self._height + (days * self.growth)
        self.set_height(sum)
        self.stats.grow_calls += 1

    def inc_age(self, days: int) -> None:
        sum = self._age + days
        self.age = self.set_age(sum)
        self.stats.age_calls += 1

    def show(self) -> None:
        print(f"{self.name}: ", end='')
        print(f"{self._height:.1f}cm, ", end='')
        print(f"{self._age} days old ")
        self.stats.show_calls += 1

    @staticmethod
    def check_age(age: int) -> None:
        print(f"Is {age} days more than a year? ->", end=" ")
        if (age > 365):
            print("True")
        else:
            print("False")

    @classmethod
    def anonymous(cls, name: str = "Anonymous", height: float = 0,
                  age: int = 0) -> Plant:
        return cls(name, height, age)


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
        print(f"Tree {self.name} now produces a shade of \
{self._height}cm long and {self.trunk_diameter}cm wide.")

    def show_stats(self):
        stats = self.Stats()
        stats.show_stats()
        print(f"{self.trunk_diameter} shade")


class Vegetable(Plant):
    def __init__(self, name: str, height: float,
                 age: int, harvest_season: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season.capitalize()
        self.nutritional_value = 0
        self.show()

    def age_and_grow(self, days: int) -> None:
        super().inc_age(days)
        super().grow(days)
        self.nutritional_value += days
        self.show()

    def show(self) -> None:
        super().show()
        print("Harvest season:", self.harvest_season)
        print("Nutritional value:", self.nutritional_value)


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self.seeds = 0
    
    def bloom(self):
        super().bloom()
        print(f"Seeds: {self.seeds}")

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    print("[asking Rose to bloom]")
    rose.bloom()
    print("\n=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    print("[asking Oak to produce shade]")
    oak.produce_shade()
    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5, 10, "April")
    print("[make Tomato grow and age for 20 days]")
    tomato.age_and_grow(20)


if __name__ == "__main__":
    main()

class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name.capitalize()
        self._height = float(height)
        self._age = age
        self.set_growth()
        print("Created: ", end='')
        self.show()

    def set_height(self, height: float):
        if (height < 0):
            print(self.name, ": Error, height can't be negative")
            print("Height update rejected")
        else:
            print("Current state:", end = " ")
            self._height += height
            print("Height updated: ", self._height, "cm", sep='')

    def set_age(self, age: int):
        if (age < 0):
            print(self.name, ": Error, age can't be negative")
            print("Age update rejected")
        else:
            print("Current state:", end = " ")
            self._age += age
            print("Age updated: ", self._age, "cm", sep='')
            self.show()

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_growth(self, growth: float = 0):
        self.growth = growth

    def grow(self, days: int):
        sum = self._height + days * self.growth
        self._height = self.set_height(sum)

    def inc_age(self, days: int):
        sum = self._age + days
        self.age = self.set_age(sum)

    def show(self):
        print(self.name, ": ",  sep='', end='')
        print(round(self._height, 2), "cm, ", sep='', end='')
        print(self._age, " days old ",  sep='')


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str):
        super().__init__(name, height, age)
        self.color = color
        print(self.name, "has not bloomed yet")

    def show(self):
        super().show()
        print("Color:", self.color)

    def bloom(self):
        print("[asking the", self.name, "to bloom]")
        self.show()
        print(self.name, "is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, trunk_diameter: float):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self.show()

    def show(self):
        super().show()
        print("Trunk diameter:", self.trunk_diameter, "cm", sep = '')

    def produce_shade(self):
        print("[asking the", self.name, "to produce shade]")
        print("Tree", self.name, "now produces a shade of", end = ' ')
        print(self._height, "cm long and ", self.trunk_diameter, "cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float,
                 age: int, harvest_season: str, nutritional_value: int):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season.capitalize()
        self.nutritional_value = 0
        self.show()

        def show(self):
            super().show()
            print("Harvest season:", self.harvest_season)
            print("Nutritional value:", self.nutritional_value)
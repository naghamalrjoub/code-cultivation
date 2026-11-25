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


def main():
    rose = Plant("rose", 15, 10)
    rose.set_age(-1)
    rose.set_height(11)


if __name__ == "__main__":
    main()

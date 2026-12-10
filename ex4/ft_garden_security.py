class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name.capitalize()
        self._height: float = height
        self._age: int = age
        self.set_growth()
        print("Created: ", end='')
        self.show()

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {self._height:.1f}cm")

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print("Age updated: ", self._age, "cm", sep='')
            self.show()

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_growth(self, growth: float = 0) -> None:
        self.growth = growth

    def grow(self, days: int) -> None:
        sum = self._height + days * self.growth
        self.set_height(sum)

    def inc_age(self, days: int) -> None:
        sum = self._age + days
        self.set_age(sum)

    def show(self) -> None:
        print(f"{self.name}: ", end='')
        print(f"{self._height:.1f}cm, ", end='')
        print(f"{self._age} days old ")


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("rose", 15, 10)
    rose.set_height(25)
    rose.set_age(30)
    print("")
    rose.set_age(-1)
    rose.set_height(-1)
    print("\nCurrent state:", end=' ')
    rose.show()


if __name__ == "__main__":
    main()

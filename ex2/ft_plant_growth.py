class Plant:
    def set_name(self, name: str):
        self.name = name.capitalize()

    def set_height(self, height: int):
        self.height = height

    def set_age(self, age: int):
        self.age = age

    def set_growth(self, growth: float):
        self.growth = growth

    def grow(self, days: int):
        self.height += (days * self.growth)

    def inc_age(self, days: int):
        self.age += days

    def show(self):
        print(self.name, ": ",  sep='', end='')
        print(round(self.height, 1), "cm, ", sep='', end='')
        print(self.age, " days old ",  sep='')


def main():
    print("=== Garden Plant Growth ===")
    total_growth = 0
    rose = Plant()

    rose.set_name("Rose")
    rose.set_age(30)
    rose.set_height(25)
    rose.set_growth(0.8)
    rose.show()

    for i in range(1, 8):
        rose.grow(1)
        rose.inc_age(1)
        print("=== Day", i, "===")
        rose.show()
        total_growth += rose.growth
    print("Growth this week: ", round(total_growth, 1), "cm", sep='')


if __name__ == "__main__":
    main()

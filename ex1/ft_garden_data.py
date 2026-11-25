class Plant:
    def set_name(self, name: str):
        self.name = name.capitalize()

    def set_height(self, height: int):
        self.height = height

    def set_age(self, age: int):
        self.age = age

    def show(self):
        print(self.name, ": ",  sep='', end='')
        print(self.height, "cm, ", sep='', end='')
        print(self.age, " days old ",  sep='')


def main():
    print("=== Garden Plant Registry ===")
    rose = Plant()
    sunflower = Plant()
    cactus = Plant()
    rose.set_name("Rose")
    rose.set_age(30)
    rose.set_height(25)
    rose.show()
    sunflower.set_name("Sunflower")
    sunflower.set_age(45)
    sunflower.set_height(80)
    sunflower.show()
    cactus.set_name("Cactus")
    cactus.set_age(120)
    cactus.set_height(15)
    cactus.show()


if __name__ == "__main__":
    main()

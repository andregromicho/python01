class Plant:
    def __init__(self, name: str, height: float, current_age: int):
        self.name = name
        self.height = height
        self.current_age = current_age

    def grow(self, growth: float):
        self.height = self.height + growth

    def age(self, aged: int):
        self.current_age = self.current_age + aged

    def show(self):
        print(
            f"{self.name}: {round(self.height, 2)}cm, "
            f"{self.current_age} days old"
        )


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    inital_height = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(7):
        print(f"=== Day {i + 1} ===")
        rose.grow(0.8)
        rose.age(1)
        rose.show()

    print(f"Growth this week: {round(rose.height - inital_height, 2)}cm")

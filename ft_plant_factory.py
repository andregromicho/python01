class Plant:
    def __init__(self, name: str, height: float, current_age: int):
        self.name = name.capitalize()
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
    garden = [
        Plant("rose", 25, 30),
        Plant("oak", 50, 35),
        Plant("cactus", 90, 50),
        Plant("sunflower", 5, 10),
        Plant("fern", 10, 15)
    ]
    print("=== Plant Factory Output ===")
    for plant in garden:
        print("Created:", end="")
        plant.show()

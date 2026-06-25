class Plant:
    def __init__(self, name: str, height: float, current_age: int):
        self._name = name.capitalize()
        if height < 0:
            print("Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = height
        if current_age < 0:
            print("Error, age can't be negative")
            self._current_age = 0
        else:
            self._current_age = current_age

    def grow(self, growth: float):
        self._height = self._height + growth

    def age(self, aged: int):
        self._current_age = self._current_age + aged

    def show(self):
        print(
            f"{self._name}: {round(self._height, 2)}cm, "
            f"{self._current_age} days old"
        )

    def set_height(self, new_height: int):
        if (new_height < 0):
            print("Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = new_height
            print(f"Height updated: {new_height}cm")

    def set_age(self, new_age: int):
        if (new_age < 0):
            print("Error, age can't be negative")
            print("Age update rejected")
        else:
            self._current_age = new_age
            print(f"Age updated: {new_age} days old")

    def get_height(self) -> float:
        return (self._height)

    def get_age(self) -> int:
        return (self._current_age)


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("rose", 15, 10)
    print("Plant Created: ", end="")
    rose.show()
    print()

    rose.set_height(25)
    rose.set_age(30)
    print()

    rose.set_height(-10)
    rose.set_age(-10)
    print()

    print("Current state:", end="")
    rose.show()

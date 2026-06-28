class Plant:
    class Stats:
        def __init__(self):
            self.grow_calls = 0
            self.age_calls = 0
            self.show_calls = 0
    def __init__(self, name: str, height: float, current_age: int):
        self.name = name.capitalize()
        self.height = height
        self.current_age = current_age
        self.stats = self.Stats()

    def grow(self, growth: float):
        self.height = self.height + growth
        self.stats.grow_calls += 1

    def age(self, aged: int):
        self.current_age = self.current_age + aged
        self.stats.age_calls += 1

    def show(self):
        print(
            f"{self.name}: {round(self.height, 2)}cm, "
            f"{self.current_age} days old"
        )
        self.stats.show_calls += 1

    @staticmethod
    def is_older_than_year(current_age: int) -> bool:
        return current_age > 365
    
    @classmethod
    def create_anonymous(cls) -> Plant
        return cls(""Unknown plant", 0.0, 0)
    
class Flower(Plant):
    def __init__(self, name: str, height: float, current_age: int, color: str):
        super().__init__(name, height, current_age)
        self.color = color
        self.bloomed = False

    def bloom(self):
        self.bloomed = True
    
    def show(self):
        super().show()
        print(f"Color: {self.color}")
        if self.bloomed == False:
            print("Rose has not bloomed yet")
        elif self.bloomed == True:
            print("Rose is blooming beautifully!")

class Seed(Flower)
    def __init__(self, name: str, height: float, current_age: int, color: str):
        super().__init__(name, height, current_age, color)
        self.seeds = 0

    def show(self):
        super().show()
        if self.bloomed:
            self.seeds = 42
        print(f"Seeds: {self.seeds}")

class Tree(Plant):
    def __init__(self, name: str, height: float, current_age: int, trunk_diameter: float):
        super().__init__(name, height, current_age)

        self.trunk_diameter = trunk_diameter
    
    def produce_shade(self):
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.height}cm long and "
            f"{self.trunk_diameter}cm wide."
        )
    
    def show(self):
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, current_age: int, harvest_season: str, nutri_value: int):
        super().__init__(name, height, current_age)

        self.harvest_season = harvest_season
        self.nutri_value = nutri_value

    def grow(self, growth):
        super().grow(growth)
        self.nutri_value += growth

    def age(self, aged):
        super().age(aged)
        self.nutri_value += aged
    
    def show(self):
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutri_value}")

if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("== Flower")
    rose =Flower("rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print()

    print("=== Tree")
    oak = Tree("oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print()
    print("=== Vegetable")
    tomato = Vegetable("tomato", 5.0, 10, "April", 0)
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    tomato.grow(42.0)
    tomato.age(20)
    tomato.show()

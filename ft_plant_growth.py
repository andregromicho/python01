class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self.height = height
        self.age = age
    
    def grow(self, growth: float):
        self.growth = growth
        self.height = self.height + growth
    
    def age(self, aged: int):
        self.aged = aged
        self.age = self.age + aged


if __name__ == "__main__":
    

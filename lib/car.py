class Car:
    def __init__(self, id, make, model):
        self.id = id
        self.make = make
        self.model = model
    
    def __eq__(self, other):
        return self.__dict__ == other.__dict__
    
    def __repr__(self):
        return f"Car({self.id}, {self.make}, {self.model})"
class Student:

    def __init__(self,name,id):
        self.name=name
        self.id=id
    
    def display(self):
        print(f"Name:{self.name}")
        print(f"Id:{self.id}")

s=Student("man",20)
s.display()
class Dancer:
    def __init__(self,dance_type):
        self.dance_type = dance_type

    def display(self):
        print(f"Display Method of dancer: {self.dance_type}")    

d1 = Dancer('Classical')
d1.display()
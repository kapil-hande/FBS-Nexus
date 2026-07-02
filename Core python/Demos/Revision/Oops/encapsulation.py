class Student:
    name ="kapil"
    id="5"
    address="pune"
    salary="1500"

    # def get(self):
    def __str__(self):
        print(f"name is {self.name}\n my id is: {self.id} address is: {self.address}  salary is: {self.salary}")

s1 = Student()        

print(s1.__str__())
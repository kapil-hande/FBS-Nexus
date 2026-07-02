from abc import ABC , abstractmethod

class Emp(ABC):
    def __init__(self,id, name, sal):
        self.id = id 
        self.name = name 
        self.sal = sal
    @abstractmethod
    def clasal(self):
        # print("merepass paisa nahi hai")  
        pass

class teacher(Emp):
    def __init__(self, id, name, sal):
        super().__init__(id, name, sal)

    def clasal(self):
        return super().clasal()    

e1 = teacher(1, "kapil",121)    
print(e1.clasal())
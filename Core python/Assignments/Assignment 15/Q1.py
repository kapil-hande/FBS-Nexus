# book class 
class Book:
    def __init__(self,bid=0,bname="",price=0.0,author=""):
        self.bid = bid 
        self.bname = bname
        self.price = price 
        self.author = author 

    def showbook(self):
        print("\nBook Details")
        print("book id: ",self.bid)
        print("book name: ",self.bname)
        print("price: ",self.price)
        print("author: ",self.author)

    def __del__(self):
        print("Book Object Destroyed")

# parameterless constructor 
b1 = Book()
b1.showbook()
print("----------------------------")
# parameterized constructor
b2 = Book(101,"python programming",550,"kapil")
b2.showbook()
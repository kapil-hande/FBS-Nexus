# Book class 
class Book:
    count=0
    def __init__(self,bid=0,bname="unkonown",price=0,author="unknown"):
        self.bid = bid 
        self.bname = bname 
        self.price = price 
        self.author = author 
        Book.count += 1

    def showBook(self):
        print("\n Book ID: ",self.bid)
        print("Book Name: ",self.bname)
        print("Book Price: ",self.price)
        print("Book Author: ",self.author)    

    def __del__(self):
        print("Book object Destroyed")  

# object 
b1 = Book()
b2 = Book(101, "python",500,"guido") 
# display the output
b1.showBook()
print("##########################")
b2.showBook()
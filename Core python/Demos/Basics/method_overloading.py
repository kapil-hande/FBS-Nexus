class Method_overloading:
    def demo(self,a,b):
        print("this is the 1st method",a,b)

    def demo(selfa,b,c):
        print("this is the 2nd method")    

    def demo(self,a,b,c,d):
        print("this is the 3rd method")    

c1=Method_overloading()
c1.demo(10,20)        


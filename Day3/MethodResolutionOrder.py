class A:
    def show(self):
     print("A class")

class B:
    def show(self):
     print("B class")

class C(A,B):
   pass
    # def show(self):
    #  print("C class")     

obj=C()     #o/p- it shows the class which is initialized first
obj.show()

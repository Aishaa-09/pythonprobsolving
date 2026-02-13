class Father:
    def showA(self):
        print("A class")

class Mother:
    def showB(self):
        print("B class")

class child(Father, Mother):
    def showC(self):
        print("C class")
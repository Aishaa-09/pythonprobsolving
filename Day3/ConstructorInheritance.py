class Parent:
    def __init__(self):
        print("Parent Constructor")

class Child(Parent):
    def __init__(self):
        print("Child constructor")
    pass

obj=Child()
obj=Parent()
class Parent:
    def __init__(self):
        print("Parent Constructor")

class Child(Parent):
    def __init__(self):
        super().__init__()  # Call the parent constructor
        print("Child constructor")
    pass

# main()
obj=Child()
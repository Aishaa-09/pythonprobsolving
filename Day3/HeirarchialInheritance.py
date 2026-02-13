class GrandFather:
    def hobby(self):
        print("Hunting")

class Father(GrandFather):
    def hobby(self):
        print("Fishing")


class Child(GrandFather):
    def hobby(self):
        print("Sleep")
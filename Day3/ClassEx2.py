class Mobile:
    # Mobile(){
    
      # }

    def __init__(self):    # default constructor
        pass

    def __init__(self,brand,model,price):
        self.brand=brand
        self.model=model
        self.price=price
    def display(self):
        print("Brand",self.brand)
        print("Model",self.model)   
        print("Price",self.price)

m1=Mobile("Samsung", "S24", 75000)
m1.display()


    
    

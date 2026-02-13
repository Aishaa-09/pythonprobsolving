class payment:
    def Pay(self, amount):
        print("Payment of",amount,"made successfull")
              
class Googlepay(payment):
    def Pay(self, amount):
        print("Payment of",amount,"made successfully using googlepay")

class Card(payment):
    def Pay(self, amount):
        print("Payment of",amount,"made successfully using card")

class Cash(payment):
    def Pay(self, amount):
        print("Payment of",amount,"made successfully using cash")

def makepayment(payment_method, amount):
    payment_method.Pay(amount)

amount=int(input("Enter the amount to pay:"))
print("Choose payment method")
print("1.Google")
print("2.Card")
print("3.Cash")

choice=int(input("Enter Choice:"))

if choice==1:
    p=Googlepay()
if choice==2:
    p=Card()
if choice==3:
    p=Cash()
# else:
#     print("Invalid choice")

makepayment(p, amount)

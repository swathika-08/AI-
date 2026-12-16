
from abc import ABC, abstractmethod

class Payment(ABC):
  @abstractmethod
  def process_payment(self,amount):
    pass

  def display_message(self):
    print("Payment Processing Started")


class UPI(Payment):
  def process_payment(self,amount):
    charge=(amount*0.02)
    total=amount+charge
    print("UPI Payment")
    print("Transaction charge:",charge)
    print("Final payment:",total)


class CreditCard(Payment):
  def process_payment(self,amount):
    charge=(amount*0.05)
    total=amount+charge
    print("Credit Card Payment")
    print("Transaction charge:",charge)
    print("Final payment:",total)


class NetBanking(Payment):
  def process_payment(self,amount):
    total=amount
    print("Net Banking Payment")
    print("Transaction charge: 0")
    print("Final payment:",total)


amount=int(input("Enter the payment amount:"))
a=input("Enter U for UPI, C for Credit Card and N for Net Banking:").upper()

if a=='U':
  s=UPI()
elif a=='C':
  s=CreditCard()
elif a=='N':
  s=NetBanking()
else:
  s=False
  print("Invalid Input")

if s!=False:
  s.display_message()
  s.process_payment(amount)

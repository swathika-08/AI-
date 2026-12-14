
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
    print("Final payment amount:",total)


class CreditCard(Payment):
  def process_payment(self,amount):
    charge=(amount*0.05)
    total=amount+charge
    print("Credit Card Payment")
    print("Transaction charge:",charge)
    print("Final payment amount:",total)


class NetBanking(Payment):
  def process_payment(self,amount):
    total=amount
    print("Net Banking Payment")
    print("Transaction charge: 0")
    print("Final payment amount:",total)


amount=int(input("Enter the payment amount:"))

u=UPI()
c=CreditCard()
n=NetBanking()

a=input("Enter U for UPI, C for Credit Card and N for Net Banking:").upper()

if a=='U':
  s=u
elif a=='C':
  s=c
elif a=='N':
  s=n
else:
  s=False
  print("Invalid Input")

if s!=False:
  s.display_message()
  s.process_payment(amount)

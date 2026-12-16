
class Library:
  def __init__(self,book_name,author,available_copies):
    self.__book_name=book_name
    self.__author=author
    self.__available_copies=available_copies

  def borrow_book(self):
    if self.__available_copies>0:
      self.__available_copies=self.__available_copies-1
      print("Book borrowed successfully")
    else:
      print("No copies available")

  def return_book(self):
    self.__available_copies=self.__available_copies+1
    print("Book returned successfully")

  def get_available_copies(self):
    print("Available copies:",self.__available_copies)


book=input("Enter the book name:")
author=input("Enter the author name:")
available_copies=int(input("Enter the available copies:"))

b=Library(book,author,available_copies)

c='Y'
while c=='Y':
  a=input("Enter B to borrow, R to return and C to check copies:").upper()

  if a=='B':
    b.borrow_book()

  elif a=='R':
    b.return_book()

  elif a=='C':
    b.get_available_copies()

  else:
    print("Invalid Input")

  c=input("Do you want to continue (Y/N):").upper()

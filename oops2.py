
class Employee:
  def __init__(self,name,basic_salary):
    self.name=name
    self.basic_salary=basic_salary

  def calculate_salary(self):
    print("Employee:",self.name)
    print("Salary:",self.basic_salary)


class Developer(Employee):
  def calculate_salary(self):
    salary=self.basic_salary+(self.basic_salary*0.20)
    print("Employee:",self.name)
    print("Salary:",salary)


class Manager(Employee):
  def calculate_salary(self):
    salary=self.basic_salary+(self.basic_salary*0.30)
    print("Employee:",self.name)
    print("Salary:",salary)


class Intern(Employee):
  def calculate_salary(self):
    salary=self.basic_salary+2000
    print("Employee:",self.name)
    print("Salary:",salary)


a=input("Enter Developer name:")
b=int(input("Enter basic salary:"))
d=Developer(a,b)

a=input("Enter Manager name:")
b=int(input("Enter basic salary:"))
m=Manager(a,b)

a=input("Enter Intern name:")
b=int(input("Enter basic salary:"))
i=Intern(a,b)

employees=[d,m,i]

for emp in employees:
  emp.calculate_salary()
  

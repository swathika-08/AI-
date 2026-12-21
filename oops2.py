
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

position=input("Enter d for developer, m for manager, i for intern:").upper()
if position=='D':
  a=input("Enter Developer name:")
  b=int(input("Enter basic salary:"))
  s=Developer(a,b)
elif position=='M':
  a=input("Enter Manager name:")
  b=int(input("Enter basic salary:"))
  s=Manager(a,b)
elif position=='I':
  a=input("Enter Intern name:")
  b=int(input("Enter basic salary:"))
  s=Intern(a,b)
else:
  print("Invalid Input")

employees=[s]
print(employees)
for emp in employees:
  emp.calculate_salary()
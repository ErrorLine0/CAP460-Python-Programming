#-- Python Constructors --

# class Student:
#     def __init__(self):
#         self.name = "Ashley"
#         self.age = 20
#     def display(self):
#         print(self.name, self.age)

# s1 = Student()
# s1.display()


# -- Parameterised Constructors --
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def display(self):
#         print("Student name : ", self.name)
#         print("Student age : ", self.age)
#
# s1 = Student("Ashley",20)
# s2 = Student("Priya", 22)
#
# s1.display()
# s2.display()

# -- Constructor with default arguments --
# class Employee:
#     def __init__(self, name, salary = 15000):
#         self.name = name
#         self.salary = salary
#
# e1 = Employee("Ashley")
# e2 = Employee("Priya", 25000)
#
# print("Employee Name : ",e1.name, "\nEmployee Salary : ",e1.salary, "\n")
# print("Employee Name : ",e2.name, "\nEmployee Salary : ",e2.salary)

# -- Constructor overloading --
class BankAccount:
    def __init__(self, name = "Unknown", balance = 0):
        self.name = name
        self.balance = balance

    def display(self):
        print("Account Holder : ", self.name)
        print("Balance : ", self.balance)

a1 = BankAccount()
a2 = BankAccount("Ashley")
a3 = BankAccount("Priya", 5000)

a1.display()
a2.display()
a3.display()



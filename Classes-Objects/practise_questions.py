# -- Practise Questions --

# 1. Create a Student class and initialise student details
class Student:
    def __init__(self, name, age, course, fav_course):
        self.name = name
        self.age = age
        self.course = course
        self.fav_course = fav_course

    def display(self):
        print("Student name : ", self.name)
        print("Student age : ", self.age)
        print("Student age : ", self.course)
        print("Student favourite course : ", self.fav_course)

s1 = Student("Ashley",20,"Python Programming","Digital Forensics")
s1.display()

# -- Question 2 : Create an Employee class with name, ID and salary
class Employee:
    def __init__(self, name, ID, salary):
        self.name = name
        self.ID = ID
        self.salary = salary

    def display(self):
        print("Employee name : ", self.name)
        print("Employee ID : ", self.ID)
        print("Employee : ", self.salary)

e1 = Employee("Ashley", 1240001, 58000)
e1.display()

# -- Question 3 : Create a BankAccount class with default balance
class Bank_Account:
    def __init__(self, account_no, balance = 0):
        self.account_no = account_no
        self.balance = balance
    def display(self):
        print("Account Number : ", self.account_no)
        print("Balance : ", self.balance)
ba1 = Bank_Account(123772, 5000)
ba1.display()
ba2 = Bank_Account(8922122)
ba2.display()

# --Question 4 : Create a Rectangle class and calculate area
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def calculate_Area(self):
        return self.width * self.length
    def display(self):
        print(f"Area of rectangle with {self.width} width and {self.length} length is {self.calculate_Area()}")

r1 = Rectangle(5,3)
r1.calculate_Area()
r1.display()

# --Question 5 : Create a Mobile class with brand and price




#Viva Topics
# - File handling
# - Exception Handling
# - Object Oriented Programming upto Methonds and members

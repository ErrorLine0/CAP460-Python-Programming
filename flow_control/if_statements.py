# Python Program Flow Control

# -- Conditional Blocks : Used to make decisions and execute code based on conditions

# 1. Simple if statement : Executes block only if the condition is True
temperature = 35
if temperature > 30:
    print("It is a hot day")

# 2. if-else statement : Provides an alternative block when the condition is False
age = 16
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

# 3. if-elif-else ladder : Checks multiple conditions sequentially
marks = 82
if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
else:
    print("Grade: F")

# 4. Nested if statement : An if statement placed inside another if statement
num = 12
if num > 0:
    if num % 2 == 0:
        print("Positive even number")
    else:
        print("Positive odd number")

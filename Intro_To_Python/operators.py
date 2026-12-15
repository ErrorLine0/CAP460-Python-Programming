# #Python Operators
# # -- Arithmetic Operators : Used for basic mathematical calculations
# #Addition
# sum = 10 + 6
# print(sum)

# #Subtraction
# difference = 10 - 6
# print(difference)

# #Multiplication
# product = 10 * 6
# print(product)

# #Division
# Quotient = 10 / 6
# print(Quotient)

# #Floor Division
# result = 10 // 6
# print(result)

# #Modulus
# result = 10 % 6
# print(result)

# #Exponention
# result = 10 ** 6
# print(result)

# -- Comparison Operators : Used to compare two values and return a boolean(True or False)
#Equal to
# print(10 == 6)
# print(10 == 10)

# #Not equal to
# print(10 != 6)
# print(10 != 10)

# #Greater than
# print(10 > 6)
# print(6 > 10)

# #Less than
# print(10 < 6)
# print(6 < 10)

# #Greater than or equal to
# print(10 >= 6)
# print(10 >= 10)

# #Less than or equal to
# print(10 <= 6)
# print(10 <= 10)

# -- Logical Operators : Used to combine conditional statements
# and : Returns True if both statements are True
# num1 = 10
# print(num1 > 5 and num1 < 15)

# # or : Returns True if at least one if the statements is True
# print(num1 > 5 or num1 < 2)

# # not : Reverses the boolean result (True becomes False)
# print(not(num1 > 5 and num1 < 15))

# - Membership Operators : Used to check membership of an element inside a given sequence eg List, Set etc
fruits = ["Apple","Banana","Orange"]
print("Apple" in fruits)
print("Grapes" in fruits)

# -  Bitwise Operators : Used to perform bit-by-bir operations onbinary numbers
a = 10
b = 4
# Bitwise AND
print(a & b)
#Bitwise OR
print(a | b)
#Bitwise XOR
print(a ^ b)
#Bitwise NOT
print(~a)
#Left Shift
print(a << 2)
#Right shift
print(a >> 2)

# - Identity Operators : Used to check if two variables point to the exact same object in memory not just if they are equal
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print(a is b)
print(a is c)
print(a is not c)
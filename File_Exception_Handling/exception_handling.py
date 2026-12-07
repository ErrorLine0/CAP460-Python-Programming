#Error Handling in Python
# print(10 / 0)
# int("abc")

#Example 1
# try:
#     age = int(input("Age : "))
# except ValueError:
#     print("Enter digits only")
# else:
#     print("Age is ", age)

# #Example 2
# try:
#     f = open("data.txt")
# except FileNotFoundError as e:
#     print("Problem : ",e)
# print("Program Continues")

#Example 3
# try:
#     n = int(input("Number : "))
#     print(10 / n)
# except ValueError:
#     print("Not a number")
# except ZeroDivisionError:
#     print("Cannot divide by zero")

#Example 4 : Nested Try Blocks
# try:
#     f = open("marks.txt")
#     try:
#         m = int(f.readline())
#         print(m)
#     except ValueError:
#         print("Bad Data")
# except FileNotFoundError:
#     print("File not found")

#Example 5
# f = open("marks.txt", "w")
# try:
#     f.write("Hi")
#     x = 1 / 0
# finally:
#     f.close()
#     print("File Closed")

#Example 6: User Defined Exceptions
class InsufficientFunds(Exception):
    pass
def withdraw(bal, amt):
    if amt > bal:
        raise InsufficientFunds("Low balance")
    return bal - amt

print(withdraw(70,35))

#Exercise : Function to check Palindme or not

def checkPali(input_text, first, last):
    input_text = input("Enter Text to check : ")

    if input_text.len <= 2:
        return False
    else:
        first = input_text[0]
        last = input_text[-1]
        for i in range(first, last):
            if input_text[i] == first:
                return True
            
















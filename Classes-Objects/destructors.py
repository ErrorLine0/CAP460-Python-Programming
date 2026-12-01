# #-- Destructors --
# - A destructor is a special method named __del__ in python. It is automatically called  when an object is about to be destroyed

# class MyClass:
#     def __init__(self, name):
#         self.name = name
#         print(f"Object {self.name} created")
#     def __del__(self):
#         print(f"Object {self.name} destroyed")

# obj1 = MyClass("Object 1")
# obj2 = MyClass("Object 1")

# del obj1
# del obj2

# -- Reference Count --
# - Reference Count Zero means that an object is no longer existing and the interprter has destroyed its a memory management technique

class Student:
    def __init__(self):
        print("Object Created")
    def __del__(sefl):
        print("Object destroyed")

s1 = Student()
s2 = s1

del s1
print("After deleting s1")

del s2 
print("After deleting s2")

# # -- Garbage Collection
# - An automatic memory management process in python that identifies objects that are no longer accessible or needed and reclaims the memory occupied by them








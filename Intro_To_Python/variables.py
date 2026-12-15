# -- Variables and Data types
# -- Numeric Data Types : Used to store numerical values

# Integer (int) : Whole numbers without decimals (positive, negative, or zero)
age = 21
negative_num = -50
print(age)
print(type(age))

# Float (float) : Numbers with decimal points
price = 99.95
scientific_num = 2.5e3  # 2.5 * 10^3 = 2500.0
print(price)
print(scientific_num)
print(type(price))

# Complex (complex) : Numbers with a real part and an imaginary part (j)
complex_num = 3 + 4j
print(complex_num)
print(type(complex_num))
# Accessing real and imaginary parts
print(complex_num.real)
print(complex_num.imag)

# Type Conversion (Casting) : Converting between numeric types
int_to_float = float(age)
print(int_to_float)

float_to_int = int(price)  # Truncates the decimal part
print(float_to_int)

int_to_complex = complex(age)
print(int_to_complex)


# -- Sequence Data Types : Ordered collections of items indexed starting from 0

# 1. String (str) : Immutable (unchangeable) sequence of characters
course_name = "Python Programming"
print(course_name)
print(type(course_name))

# String Indexing (Accessing single characters)
print(course_name[0])    # First character: P
print(course_name[-1])   # Last character: g

# String Slicing (Extracting a substring)
print(course_name[0:6])  # Python

# String Concatenation and Repetition
greeting = "Hello" + " " + "World"
print(greeting)
repeat_text = "Hi! " * 3
print(repeat_text)
print(len(course_name))  # Length of string


# 2. List (list) : Mutable (changeable) ordered collection that allows mixed data types
student_info = ["Rahul", 20, 88.5, True]
print(student_info)
print(type(student_info))

# List Indexing and Slicing
print(student_info[0])    # Rahul
print(student_info[1:3])  # [20, 88.5]

# Modifying a List (Mutability)
student_info[1] = 21              # Updating an existing element
print(student_info)

student_info.append("Punjab")     # Adding an element to the end
print(student_info)

student_info.insert(1, "B.Tech")  # Inserting at a specific index
print(student_info)

student_info.remove(True)         # Removing a specific value
print(student_info)

popped_item = student_info.pop()  # Removes and returns the last item
print(popped_item)
print(student_info)


# 3. Tuple (tuple) : Immutable (unchangeable) ordered collection
coordinates = (30.7333, 76.7794, 30.7333)
print(coordinates)
print(type(coordinates))

# Tuple Indexing and Slicing
print(coordinates[0])    # 30.7333
print(coordinates[-1])   # 30.7333
print(coordinates[0:2])  # (30.7333, 76.7794)

# Tuple Built-in Methods
print(coordinates.count(30.7333))  # Counts occurrences of a value
print(coordinates.index(76.7794))  # Finds the first index of a value

# Tuple Unpacking
latitude, longitude, duplicate = coordinates
print(latitude)
print(longitude)

# Note: Tuples cannot be modified after creation
# coordinates[0] = 25.0  # Uncommenting this line will raise a TypeError


# -- Common Operations Across All Sequences
numbers_list = [10, 20, 30, 40]
numbers_tuple = (50, 60)

# Length check using len()
print(len(numbers_list))

# Concatenation (combining same sequence types)
combined_list = numbers_list + [50, 60]
print(combined_list)

combined_tuple = numbers_tuple + (70, 80)
print(combined_tuple)

# Repetition using *
repeated_tuple = numbers_tuple * 2
print(repeated_tuple)

# -- For Loops : Used to iterate over a sequence (list, tuple, string, or range)

# 1. Iterating over a list
subjects = ["Math", "Physics", "Python"]
for subject in subjects:
    print(subject)

# 2. Iterating over a string
word = "Code"
for letter in word:
    print(letter)

# 3. Using range() function : Generates a sequence of numbers
# range(5) generates 0, 1, 2, 3, 4
for i in range(5):
    print(i)

# range(start, stop, step) -> 2, 4, 6, 8
for even in range(2, 10, 2):
    print(even)


# -- While Loops : Repeats a block of code as long as a given condition remains True

# Counting from 1 to 5
count = 1
while count <= 5:
    print(count)
    count += 1  # Incrementing to avoid an infinite loop


# -- Loop Manipulation Statements : Used to alter the normal execution of loops

# 1. break : Exits the loop immediately when a condition is met
print("--- break example ---")
for num in range(1, 10):
    if num == 5:
        break  # Stops the loop completely at 5
    print(num)

# 2. continue : Skips the current iteration and moves to the next one
print("--- continue example ---")
for num in range(1, 6):
    if num == 3:
        continue  # Skips printing 3
    print(num)

# 3. pass : Null statement used as a placeholder where code will be written later
print("--- pass example ---")
for num in range(1, 4):
    if num == 2:
        pass  # Does nothing; prevents syntax error for an empty block
    print(num)

# 4. else with loops : Runs only if the loop finishes normally without hitting a break
print("--- loop else example ---")
for num in range(1, 4):
    print(num)
else:
    print("Loop completed without any break")

# Loop else when break occurs (else block will NOT execute)
print("--- loop else with break ---")
for num in range(1, 4):
    if num == 2:
        break
    print(num)
else:
    print("This will not be printed because the loop broke early")

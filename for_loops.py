# 1. Basic For Loop
for i in range(5):
    print(i)

# 2. For Loop with String
name = "Manu"
for letter in name:
    print(letter)

# 3. For Loop with List
fruits = ["Apple", "Mango", "Orange"]

for fruit in fruits:
    print(fruit)

# 4. Range Function
for i in range(1, 11):
    print(i)

# 5. Range with Step
for i in range(2, 11, 2):
    print(i)

# 6. Enumerate Function
subjects = ["Python", "Java", "C++"]

for index, subject in enumerate(subjects, start=1):
    print(index, subject)

# 7. Nested For Loop
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)

# 8. Pattern Printing
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()
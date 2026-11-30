
# Day 6: Lists - Operations, Methods and Functions

# Creating a list
fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Original List:", fruits)

# Accessing list elements
print("First Fruit:", fruits[0])
print("Last Fruit:", fruits[-1])

# List Operations
fruits.append("Grapes")
print("After Append:", fruits)

fruits.insert(1, "Pineapple")
print("After Insert:", fruits)

fruits.remove("Banana")
print("After Remove:", fruits)

fruits.pop()
print("After Pop:", fruits)

# Updating list elements
fruits[0] = "Strawberry"
print("After Updating:", fruits)

# List Functions
numbers = [10, 20, 30, 40, 50]

print("\nNumbers:", numbers)
print("Length:", len(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))

# List Methods
numbers.sort()
print("Sorted List:", numbers)

numbers.reverse()
print("Reversed List:", numbers)

numbers.extend([60, 70])
print("Extended List:", numbers)

print("Count of 20:", numbers.count(20))
print("Index of 30:", numbers.index(30))

# Checking membership
print("Is 40 present?", 40 in numbers)

# List slicing
print("First Three Elements:", numbers[0:3])

# Looping through a list
print("\nAll Numbers:")
for num in numbers:
    print(num)

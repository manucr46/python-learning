# Python Tuples and Sets - Operations and Methods
# ---------------- TUPLES ----------------
print("===== TUPLES =====")
# Creating a tuple
fruits = ("Apple", "Banana", "Mango", "Orange")
print("Original Tuple:", fruits)
# Accessing tuple elements
print("First Element:", fruits[0])
print("Last Element:", fruits[-1])
# Tuple operations
numbers = (10, 20, 30, 40)
more_numbers = (50, 60)
print("Tuple Length:", len(numbers))
print("Tuple Concatenation:", numbers + more_numbers)
print("Tuple Repetition:", numbers * 2)
print("Tuple Slicing:", numbers[1:3])
# Tuple methods
values = (10, 20, 10, 30, 10)
print("Count of 10:", values.count(10))
print("Index of 20:", values.index(20))
# ---------------- SETS ----------------
print("\n===== SETS =====")
# Creating sets
A = {10, 20, 30, 40, 50}
B = {30, 40, 50, 60, 70}
print("Set A:", A)
print("Set B:", B)
# Set operations
print("Union:", A.union(B))
print("Intersection:", A.intersection(B))
print("Difference A-B:", A.difference(B))
print("Difference B-A:", B.difference(A))
print("Symmetric Difference:", A.symmetric_difference(B))
# Set methods
A.add(80)
print("After Adding 80:", A)
A.remove(20)
print("After Removing 20:", A)
A.discard(100)
print("After Discarding 100:", A)
print("Is 30 Present?", 30 in A)
# Set length
print("Set Length:", len(A))
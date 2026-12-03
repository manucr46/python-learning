# Python Dictionaries - Operations, Methods and Functions

# Creating a Dictionary
student = {
    "name": "Manu",
    "age": 19,
    "course": "Computer Science",
    "college": "Engineering College"
}

# Display Dictionary
print("Student Details:", student)

# Accessing Dictionary Values
print("Name:", student["name"])
print("Age:", student.get("age"))

# Adding New Items
student["city"] = "Mysuru"
print("After Adding:", student)

# Updating Values
student["age"] = 20
print("After Updating:", student)

# Removing Items
student.pop("college")
print("After Removing:", student)

# Dictionary Methods
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

# Using update()
student.update({"skills": "Python"})
print("After Update Method:", student)

# Using setdefault()
student.setdefault("country", "India")
print("After Setdefault:", student)

# Using len() Function
print("Total Items:", len(student))

# Using type() Function
print("Data Type:", type(student))

# Using Membership Operator
print("name" in student)

# Looping Through Dictionary
for key, value in student.items():
    print(key, ":", value)

# Copying Dictionary
new_student = student.copy()
print("Copied Dictionary:", new_student)

# Clearing Dictionary
new_student.clear()
print("Cleared Dictionary:", new_student)
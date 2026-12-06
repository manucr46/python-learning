# Python Conditional Statements
# Topics: if, elif, else

# Example 1: if statement
age = 20

if age >= 18:
    print("You are eligible to vote.")


# Example 2: if-else statement
number = 7

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# Example 3: if-elif-else statement
marks = 85

if marks >= 90:
    print("Grade A+")
elif marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")


# Example 4: Positive, Negative or Zero
num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")
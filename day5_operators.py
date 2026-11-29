#Python Day 5 - Operators

a = 10
b = 3

#1. Arithmetic Operators

print(”—– Arithmetic Operators —–”)
print(“Addition:”, a + b)
print(“Subtraction:”, a - b)
print(“Multiplication:”, a * b)
print(“Division:”, a / b)
print(“Modulus:”, a % b)
print(“Exponent:”, a ** b)
print(“Floor Division:”, a // b)

#2. Comparison Operators

print(”\n—– Comparison Operators —–”)
print(“Equal:”, a == b)
print(“Not Equal:”, a != b)
print(“Greater Than:”, a > b)
print(“Less Than:”, a < b)
print(“Greater or Equal:”, a >= b)
print(“Less or Equal:”, a <= b)

#3. Logical Operators

print(”\n—– Logical Operators —–”)
print(“AND:”, a > 5 and b < 5)
print(“OR:”, a > 15 or b < 5)
print(“NOT:”, not(a > b))

#4. Assignment Operators

print(”\n—– Assignment Operators —–”)
x = 10
print(“Original:”, x)

x += 5
print(“Add Assignment:”, x)

x -= 3
print(“Subtract Assignment:”, x)

x *= 2
print(“Multiply Assignment:”, x)

x /= 4
print(“Divide Assignment:”, x)

x //= 2
print(“Floor Division Assignment:”, x)

x %= 3
print(“Modulus Assignment:”, x)

#5. Bitwise Operators

print(”\n—– Bitwise Operators —–”)
print(“AND:”, a & b)
print(“OR:”, a | b)
print(“XOR:”, a ^ b)
print(“NOT:”, ~a)
print(“Left Shift:”, a << 1)
print(“Right Shift:”, a >> 1)

#6. Membership Operators

print(”\n—– Membership Operators —–”)
fruits = [“Apple”, “Banana”, “Mango”]
print(“Apple in fruits:”, “Apple” in fruits)
print(“Orange in fruits:”, “Orange” in fruits)
print(“Orange not in fruits:”, “Orange” not in fruits)
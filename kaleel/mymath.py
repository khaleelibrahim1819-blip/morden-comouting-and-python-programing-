# mymath.py
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Division by zero is not allowed"
    return a / b

# use_mymath.py
import mymath
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition =", mymath.add(a, b))
print("Subtraction =", mymath.subtract(a, b))
print("Multiplication =", mymath.multiply(a, b))
print("Division =", mymath.divide(a, b))

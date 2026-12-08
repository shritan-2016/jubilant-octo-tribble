def add(a, b):
    print("Addition =", a + b)

def subtract(a, b):
    print("Subtraction =", a - b)

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

choice = input("Enter choice (1 or 2): ")

if choice == '1':
    add(num1, num2)

elif choice == '2':
    subtract(num1, num2)

else:
    print("Invalid choice!")

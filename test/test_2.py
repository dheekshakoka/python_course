try:
    num1 = int(input("pick number1: "))
    num2 = int(input("pick number2: "))
except ValueError:
    print("You entered an invalid number")

def add(a,b):
    return (a + b)
print(add(num1,num2))

def subtract(a,b):
    return (a - b)
print(subtract(num1,num2))

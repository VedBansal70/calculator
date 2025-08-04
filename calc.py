def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def multi(a, b):
    return a * b

def div(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero"

def fun1():
    a = float(input("Enter number 1: "))
    b = float(input("Enter number 2: "))

    while True:
        try:
            t = int(input("Enter 1 for +, 2 for -, 3 for *, 4 for /, 5 to exit: "))
            if t == 1:
                print("Result:", add(a, b))
            elif t == 2:
                print("Result:", sub(a, b))
            elif t == 3:
                print("Result:", multi(a, b))
            elif t == 4:
                print("Result:", div(a, b))
            elif t == 5:
                print("Exiting calculation menu.")
                break
            else:
                print("Enter a correct choice (1-5)")
        except ValueError:
            print("Invalid input. Please enter a number.")

while True:
    fun1()
    restart = input("\nDo you want to start a new calculation? (y/n): ").lower()
    if restart != 'y':
        print("Program terminated.")
        break

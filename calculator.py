logo='''
 _____________________
|  _________________  |
| | JO           0. | |
| |_________________| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | x | |
| |___|___|___| |___| |
| | . | 0 | = | | / | |
| |___|___|___| |___| |
|_____________________|

'''
print(logo)

def add(n1,n2):
    return n1+n2

def subtract(n1,n2):
    return n1-n2

def multiply(n1,n2):
    return n1*n2

def divide(n1,n2):
    return n1/n2

operations={
    "+":add,
    "-":subtract,
    "*":multiply,
    "/":divide
}
def calculator():
    repeat=True
    n1=float(input("What's the first number?: "))
    while repeat:
        n2=float(input("What's the second number?: "))
        print('Available operations: "+", "-", "*", "/"')
        operation_symbol=input("Pick an operation from the line above: ")

        calculation_function=operations[operation_symbol]
        answer=calculation_function(n1,n2)
        print(f"{n1} {operation_symbol} {n2} = {answer}")
        choice=input(f"Type 'y' to continue calculating with {answer}, or type 'n' to start a new calculation: ").lower()
        if choice=="y":
            n1=answer
        else:
            repeat=False
            print("Starting a new calculation...")
            calculator()
calculator()

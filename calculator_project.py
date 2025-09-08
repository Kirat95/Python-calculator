
def str_to_bool(s):
    return s.lower() in ["yes","true","1"]

def add(num1,num2):
    return num1 + num2

def subtract(num1,num2):
    return num1 - num2

def multiplication(num1,num2):
    return num1 * num2

def division(num1,num2):
    if num2 == 0:
        return "could not divide by zero"
    return num1 / num2

def exponential(num1,num2):
    return num1**num2

def modulus(num1,num2):
    return num1%num2

def floor_division(num1,num2):
    return num1//num2


cont = True

operations = {
    '+': add,
    '-':subtract,
    '*':multiplication,
    '/':division,
    '^':exponential,
    '%':modulus,
    '//':floor_division}

while cont :

    try:
        num1 = int(input("Enter the first number\n"))
        num2 = int(input("Enter the second number\n"))
    except ValueError:
        print("Enter only number please")
        continue

    oper = input("Enter the operator (+,-,*,/,^,%,//):\n")

    # if oper == "+":
    #     print(f"Sum of {num1} and {num2} is ", add(num1,num2))
    #
    # elif oper == "-":
    #     print(f"The subtraction of {num1} and {num2} is ", subtract(num1,num2))
    #
    # elif oper == "*":
    #     print(f"The multiplication of {num1} and {num2} is ",multiplication(num1,num2))
    #
    # elif oper == "/":
    #     print(f"The division of {num1} and {num2} is " , division(num1,num2))
    #
    if oper in operations:
        print("Result: ",operations[oper](num1,num2))
    else:
        print("Invalid operator")

    cont = str_to_bool(input("Another calculation?"))


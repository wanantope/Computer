def plus(num1, num2):
    return num1 + num2
def minus(num1, num2):
    return num1 - num2
def multiply(num1, num2):
    return num1 * num2
def divide(num1, num2):
    try:
        return num1 / num2
    except ZeroDivisionError:
        return "Error: Can't divide by zero"
def power(num1, num2):
    try:
        return num1 ** num2
    except OverflowError:
        return "Error: Result too large"
operation = {
    "+": plus,
    "-": minus,
    "*": multiply,
    "/": divide,
    "**": power
}

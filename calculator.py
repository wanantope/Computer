from operations import *
def calculate():
    while True:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            for op in operation: print(f'--- {op}')
            operator = input("Enter operator: ")
            if operator in operation:
                func = operation[operator]
                result = func(num1, num2)
                print(result)

            else:
                print("Invalid operator")
            while True:
                question = input("Do you want to continue? (y/n): ").strip().lower()
                if question == 'y':
                    break
                elif question == 'n':
                    print("\nGoodbye!")
                    exit()
                else:
                    print("Please enter 'y' or 'n'!")

        except ValueError:
            print("Enter numbers!")
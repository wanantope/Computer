from calculator import *
def ToСountNumbers ():
    calculate()
def createFile ():
    name = input("Enter file name: ")
    with open(f'data/{name}', 'xt') as fl:
        print('File created')

def writeInFile ():
    name = input('Enter file name: ')
    text = input('Enter text: ')
    with open(f'data/{name}', 'at') as fl:
        fl.write(text)

def readFile ():
    name = input('Enter file name: ')
    with open(f'data/{name}', 'r') as fl:
        print(fl.read())

actions = {
    "create": createFile,
    "write": writeInFile,
    "read": readFile,
    "calculator": ToСountNumbers
}

while True:
    try:
        # Выводим доступные действия
        print("\nAvailable actions:")
        for op in actions:
            print(f"--- {op}")

        # Запрашиваем действие у пользователя
        action = input("\nEnter action (or 'exit' to quit): ").strip().lower()

        # Выход из программы
        if action == "exit":
            print("Goodbye!")
            break

        # Проверяем, есть ли действие в словаре
        if action in actions:
            actions[action]()  # Вызываем соответствующую функцию
        else:
            print("Error: Unknown action. Try again.")

    except FileNotFoundError:
        print("Error: File not found. Check the name, create the file or try again.")
    except Exception as e:
        print(f"Error: {e}. Something went wrong.")



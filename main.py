import sys


def main():
    while True:
        print('1. Ввод размера массива')
        print('2. Создание массива')
        print('3. Просмотр созданного массива')
        print('4. Выполнение функции')
        print('5. Выход')
        choice = input()
        match choice:
            case "1":
                pass
            case "2":
                pass
            case "3":
                pass
            case "4":
                pass
            case "5":
                sys.exit(0)
            case _:
                print("Некорректный ввод")

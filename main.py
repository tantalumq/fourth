import sys
from random import randint


def main():
    height = 0
    width = 0
    arr = []

    while True:
        print('1. Ввод размера массива')
        print('2. Создание массива')
        print('3. Просмотр созданного массива')
        print('4. Выполнение функции')
        print('5. Выход!')
        choice: str = input('> ')
        match choice:
            case "1":
                height = int(input('Введите кол-во строк\n> '))
                width = int(input('Введите кол-во столбцов\n> '))
            case "2":
                if height <= 0 or width <= 0:
                    print('Кол-во строк и столбцов должны быть больше нуля')
                    continue

                print('Ввести...')
                print('1. Вручную')
                print('2. Автоматически')
                print('3. Назад!')
                create_choice: str = input('> ')
                match create_choice:
                    case "1":
                        arr = []
                        for i in range(height):
                            row = []
                            for j in range(width):
                                element = int(input(f'Эллемент [{i}, {j}]> '))
                                row.append(element)
                            arr.append(row)
                    case "2":
                        arr = []
                        for i in range(height):
                            row = []
                            for j in range(width):
                                element = randint(0, 100)
                                row.append(element)
                            arr.append(row)
                    case "3":
                        continue
            case "3":
                for row in arr:
                   print(" ".join([f"{n:<4}" for n in row]))
            case "4":
                pass
            case "5":
                sys.exit(0)
            case _:
                print("Некорректный ввод")

if __name__ == '__main__':
    main()

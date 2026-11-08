import sys
from random import randint

import numpy as np


def func_a(arr):
    column_sums = np.sum(arr, axis=0)
    row_sums = np.sum(arr, axis=1)

    print('Суммы столбцов:', column_sums)
    print('Суммы строк:', row_sums)


def func_b(arr):
    print('Сумма: ', np.triu(arr, k=1).sum())

def func_c(arr):
    k = 0
    for row in np.triu(arr, k=1):
        for el in row:
            if el > 0:
                k += 1
    print('Кол-во:', k)

def func_d(arr):
    print('Отсортированный массив:')
    for row in np.sort(arr, axis=0):
        print(" ".join([f"{n:<4}" for n in row]))

def func_e(arr):
    row_sums = np.sum(arr, axis=1)
    max_idx = np.argmax(row_sums)

    print(f"Строка с наибольшей суммой (индекс = {max_idx}, сумма = {row_sums[max_idx]}): {arr[max_idx]}")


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
                    case _:
                        print('Некорректный ввод')
            case "3":
                if arr == []:
                    print('Пустой массив')
                    continue
                for row in arr:
                   print(" ".join([f"{n:<4}" for n in row]))
            case "4":
                if arr == []:
                    print('Пустой массив')
                    continue
                print('Выполнить...')
                print('a. Вычислить сумму элементов каждого столбца и строки.')
                print('b. Вычислить сумму элементов массива, расположенных выше главной диагонали.')
                print('c. Найти количество положительных элементов массива, расположенных выше главной диагонали.')
                print('d. Упорядочить по возрастанию элементы каждого столбца матрицы.')
                print('e. Найти строку с наибольшей суммой элементов..')
                choice = input('> ').lower()
                match choice:
                    case 'a':
                        func_a(arr)
                        print('0. Назад!')
                        input('> ')
                    case 'b':
                        func_b(arr)
                        print('0. Назад!')
                        input('> ')
                    case 'c':
                        func_c(arr)
                        print('0. Назад!')
                        input('> ')
                    case 'd':
                        func_d(arr)
                        print('0. Назад!')
                        input('> ')

                    case 'e':
                        func_e(arr)
                        print('0. Назад!')
                        input('> ')
                    case _:
                        print("Некорректный ввод")
            case "5":
                sys.exit(0)
            case _:
                print("Некорректный ввод")

if __name__ == '__main__':
    main()

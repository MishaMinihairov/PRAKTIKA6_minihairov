import random
 
 
def get_diagonals(matrix):
    """Функция 7: главная и побочная диагонали (матрица квадратная)."""
    n = len(matrix)
    main_diag = [matrix[i][i] for i in range(n)]
    side_diag = [matrix[i][n - 1 - i] for i in range(n)]
    return main_diag, side_diag
 
 
def sum_above_main_diagonal(matrix):
    """Функция 9: сумма элементов выше главной диагонали (матрица квадратная)."""
    total = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if j > i:
                total += matrix[i][j]
    return total
 
 
def min_of_row_maxes(matrix):
    """Функция 26: минимум среди максимумов строк."""
    return min(max(row) for row in matrix)
 
 
def replace_less_than_first_row_sum(matrix):
    """Функция 29: заменяет элементы, меньшие суммы 1-й строки, на эту сумму.
    Изменяет матрицу на месте, возвращает (сумма, количество замен)."""
    first_row_sum = sum(matrix[0])
    count = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] < first_row_sum:
                matrix[i][j] = first_row_sum
                count += 1
    return first_row_sum, count
 
 
def sum_positive_in_rows_without_zeros(matrix):
    """Функция 31: сумма положительных элементов в строках без нулей."""
    total = 0
    for row in matrix:
        if 0 not in row:
            for element in row:
                if element > 0:
                    total += element
    return total
 
 
def print_menu():
    print("\nГлавное меню:")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр созданного массива")
    print("4. Выполнение функций")
    print("5. Выход")
 
 
rows, cols = 0, 0
matrix = None
 
while True:
    print_menu()
    choice = input("Выберите пункт из меню: ")
 
    if choice == '1':
        print("\nВведите размер массива")
        rows = int(input("Количество строк: "))
        cols = int(input("Количество столбцов: "))
        print(f"Размер установлен: {rows} строк, {cols} столбцов.")
 
    elif choice == '2':
        if rows == 0 or cols == 0:
            print("Сначала введите размер массива в пункте 1!")
            continue
        print("\nСоздание массива:")
        print("1. Вручную\n2. Автоматически\n3. Назад")
        sub_choice = input("Ваш выбор: ")
 
        if sub_choice == '1':
            matrix = []
            for i in range(rows):
                row = []
                for j in range(cols):
                    val = int(input(f"Элемент [{i}][{j}]: "))
                    row.append(val)
                matrix.append(row)
            print("Массив создан")
        elif sub_choice == '2':
            matrix = []
            for i in range(rows):
                row = [random.randint(-50, 100) for _ in range(cols)]
                matrix.append(row)
            print("Массив автоматически заполнен случайными числами от -50 до 100")
 
    elif choice == '3':
        if matrix is None:
            print("Массив еще не создан!")
        else:
            print("\nВаш массив:")
            for row in matrix:
                print(row)
 
    elif choice == '4':
        if matrix is None:
            print("Массив еще не создан!")
            continue
 
        while True:
            print("\nВыполнение функций")
            print("1. Функция 7: Главная и побочная диагонали")
            print("2. Функция 9: Сумма элементов выше главной диагонали")
            print("3. Функция 26: Минимум среди максимумов строк")
            print("4. Функция 29: Замена элементов меньших суммы 1-й строки")
            print("5. Функция 31: Сумма положительных элементов в строках без нулей")
            print("0. Назад")
 
            f_choice = input("Выберите функцию: ")
 
            if f_choice == '1':
                if rows != cols:
                    print("Матрица должна быть квадратной для диагоналей!")
                    continue
                diag_main, diag_sec = get_diagonals(matrix)
                print(f"Главная диагональ: {diag_main}")
                print(f"Побочная диагональ: {diag_sec}")
 
            elif f_choice == '2':
                if rows != cols:
                    print("Матрица должна быть квадратной!")
                    continue
                total_above = sum_above_main_diagonal(matrix)
                print(f"Сумма элементов выше главной диагонали: {total_above}")
 
            elif f_choice == '3':
                result_3 = min_of_row_maxes(matrix)
                print(f"Минимальный элемент среди максимальных строк: {result_3}")
 
            elif f_choice == '4':
                first_row_sum, count = replace_less_than_first_row_sum(matrix)
                print(f"Сумма элементов первой строки: {first_row_sum}")
                print(f"Массив изменен! Заменено элементов: {count}")
 
            elif f_choice == '5':
                total_sum = sum_positive_in_rows_without_zeros(matrix)
                print(f"Сумма положительных элементов в строках без нулей: {total_sum}")
 
            elif f_choice == '0':
                break
 
    elif choice == '5':
        print("Выход из программы.")
        break
 
import random
from typing import Optional

Matrix = list[list[int]]

RANDOM_MIN = -50
RANDOM_MAX = 100


def get_diagonals(matrix: Matrix) -> tuple[list[int], list[int]]:
    """Функция 7: главная и побочная диагонали (матрица квадратная)."""
    n = len(matrix)
    main_diag = [matrix[i][i] for i in range(n)]
    side_diag = [matrix[i][n - 1 - i] for i in range(n)]
    return main_diag, side_diag


def sum_above_main_diagonal(matrix: Matrix) -> int:
    """Функция 9: сумма элементов выше главной диагонали (матрица квадратная)."""
    return sum(
        matrix[i][j] for i in range(len(matrix)) for j in range(i + 1, len(matrix[i]))
    )


def min_of_row_maxes(matrix: Matrix) -> int:
    """Функция 26: минимум среди максимумов строк."""
    return min(max(row) for row in matrix)


def replace_less_than_first_row_sum(matrix: Matrix) -> tuple[int, int]:
    """Функция 29: заменяет элементы, меньшие суммы 1-й строки, на эту сумму.
    Изменяет матрицу на месте, возвращает (сумма, количество замен).
    """
    first_row_sum = sum(matrix[0])
    count = 0
    for row in matrix:
        for j, val in enumerate(row):
            if val < first_row_sum:
                row[j] = first_row_sum
                count += 1
    return first_row_sum, count


def sum_positive_in_rows_without_zeros(matrix: Matrix) -> int:
    """Функция 31: сумма положительных элементов в строках без нулей."""
    return sum(
        element for row in matrix if 0 not in row for element in row if element > 0
    )


def input_int(prompt: str, min_value: Optional[int] = None) -> int:
    """Безопасный ввод целого числа с проверкой минимального значения."""
    while True:
        try:
            value = int(input(prompt))
            if min_value is not None and value < min_value:
                print(f"Ошибка: число должно быть не меньше {min_value}.")
                continue
            return value
        except ValueError:
            print("Ошибка: введите целое число.")


def create_matrix_manual(rows: int, cols: int) -> Matrix:
    """Ручное заполнение матрицы."""
    return [
        [input_int(f"Элемент [{i}][{j}]: ") for j in range(cols)] for i in range(rows)
    ]


def create_matrix_random(rows: int, cols: int) -> Matrix:
    """Автоматическое заполнение матрицы случайными числами."""
    return [
        [random.randint(RANDOM_MIN, RANDOM_MAX) for _ in range(cols)]
        for _ in range(rows)
    ]


def print_matrix(matrix: Matrix) -> None:
    """Форматированный вывод матрицы."""
    print("\nВаш массив:")
    for row in matrix:
        print(" ".join(f"{val:4d}" for val in row))


def print_menu() -> None:
    print("\nГлавное меню:")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр созданного массива")
    print("4. Выполнение функций")
    print("5. Выход")


rows, cols = 0, 0
matrix: Optional[Matrix] = None

while True:
    print_menu()
    choice = input("Выберите пункт из меню: ").strip()

    if choice == "1":
        print("\nВведите размер массива:")
        rows = input_int("Количество строк: ", min_value=1)
        cols = input_int("Количество столбцов: ", min_value=1)
        matrix = None
        print(f"Размер установлен: {rows} строк, {cols} столбцов.")

    elif choice == "2":
        if rows == 0 or cols == 0:
            print("Сначала введите размер массива в пункте 1!")
            continue
        print("\nСоздание массива:")
        print("1. Вручную\n2. Автоматически\n3. Назад")
        sub_choice = input("Ваш выбор: ").strip()

        if sub_choice == "1":
            matrix = create_matrix_manual(rows, cols)
            print("Массив создан.")
        elif sub_choice == "2":
            matrix = create_matrix_random(rows, cols)
            print(
                f"Массив автоматически заполнен случайными числами от {RANDOM_MIN} до {RANDOM_MAX}."
            )

    elif choice == "3":
        if matrix is None:
            print("Массив еще не создан!")
        else:
            print_matrix(matrix)

    elif choice == "4":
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

            f_choice = input("Выберите функцию: ").strip()

            if f_choice == "1":
                if rows != cols:
                    print("Матрица должна быть квадратной для диагоналей!")
                    continue
                diag_main, diag_sec = get_diagonals(matrix)
                print(f"Главная диагональ: {diag_main}")
                print(f"Побочная диагональ: {diag_sec}")

            elif f_choice == "2":
                if rows != cols:
                    print("Матрица должна быть квадратной!")
                    continue
                total_above = sum_above_main_diagonal(matrix)
                print(f"Сумма элементов выше главной диагонали: {total_above}")

            elif f_choice == "3":
                result_3 = min_of_row_maxes(matrix)
                print(f"Минимальный элемент среди максимальных строк: {result_3}")

            elif f_choice == "4":
                first_row_sum, count = replace_less_than_first_row_sum(matrix)
                print(f"Сумма элементов первой строки: {first_row_sum}")
                print(f"Массив изменен! Заменено элементов: {count}")

            elif f_choice == "5":
                total_sum = sum_positive_in_rows_without_zeros(matrix)
                print(f"Сумма положительных элементов в строках без нулей: {total_sum}")

            elif f_choice == "0":
                break

    elif choice == "5":
        print("Выход из программы.")
        break

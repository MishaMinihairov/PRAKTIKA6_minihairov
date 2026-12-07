import random
from typing import Optional

Matrix = list[list[int]]

RANDOM_MIN = -50
RANDOM_MAX = 100


# --- Логика работы с матрицей ---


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


# --- Вспомогательные функции ввода/вывода ---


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


# --- Меню и навигация ---


def handle_create_matrix(rows: int, cols: int) -> Optional[Matrix]:
    """Подменю создания матрицы."""
    if rows <= 0 or cols <= 0:
        print("Сначала введите размер массива в пункте 1!")
        return None

    print("\nСоздание массива:")
    print("1. Вручную")
    print("2. Автоматически")
    print("3. Назад")
    choice = input("Ваш выбор: ").strip()

    if choice == "1":
        matrix = create_matrix_manual(rows, cols)
        print("Массив создан.")
        return matrix

    if choice == "2":
        matrix = create_matrix_random(rows, cols)
        print(
            f"Массив автоматически заполнен случайными числами от {RANDOM_MIN} до {RANDOM_MAX}."
        )
        return matrix

    if choice != "3":
        print("Неизвестный пункт меню.")

    return None


def handle_functions_menu(matrix: Matrix) -> None:
    """Подменю выполнения операций над матрицей."""
    is_square = len(matrix) == len(matrix[0])

    while True:
        print("\nВыполнение функций:")
        print("1. Функция 7: Главная и побочная диагонали")
        print("2. Функция 9: Сумма элементов выше главной диагонали")
        print("3. Функция 26: Минимум среди максимумов строк")
        print("4. Функция 29: Замена элементов меньших суммы 1-й строки")
        print("5. Функция 31: Сумма положительных элементов в строках без нулей")
        print("0. Назад")

        choice = input("Выберите функцию: ").strip()

        if choice == "1":
            if not is_square:
                print("Матрица должна быть квадратной для диагоналей!")
                continue
            main_diag, side_diag = get_diagonals(matrix)
            print(f"Главная диагональ: {main_diag}")
            print(f"Побочная диагональ: {side_diag}")

        elif choice == "2":
            if not is_square:
                print("Матрица должна быть квадратной!")
                continue
            total = sum_above_main_diagonal(matrix)
            print(f"Сумма элементов выше главной диагонали: {total}")

        elif choice == "3":
            result = min_of_row_maxes(matrix)
            print(f"Минимальный элемент среди максимальных строк: {result}")

        elif choice == "4":
            first_row_sum, count = replace_less_than_first_row_sum(matrix)
            print(f"Сумма элементов первой строки: {first_row_sum}")
            print(f"Массив изменен! Заменено элементов: {count}")

        elif choice == "5":
            total = sum_positive_in_rows_without_zeros(matrix)
            print(f"Сумма положительных элементов в строках без нулей: {total}")

        elif choice == "0":
            break

        else:
            print("Неизвестный пункт меню.")


def main() -> None:
    """Точка входа и главное меню программы."""
    rows, cols = 0, 0
    matrix: Optional[Matrix] = None

    while True:
        print("\nГлавное меню:")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт из меню: ").strip()

        if choice == "1":
            print("\nВведите размер массива:")
            rows = input_int("Количество строк: ", min_value=1)
            cols = input_int("Количество столбцов: ", min_value=1)
            matrix = None
            print(f"Размер установлен: {rows} строк, {cols} столбцов.")

        elif choice == "2":
            new_matrix = handle_create_matrix(rows, cols)
            if new_matrix is not None:
                matrix = new_matrix

        elif choice == "3":
            if matrix is None:
                print("Массив еще не создан!")
            else:
                print_matrix(matrix)

        elif choice == "4":
            if matrix is None:
                print("Массив еще не создан!")
            else:
                handle_functions_menu(matrix)

        elif choice == "5":
            print("Выход из программы.")
            break

        else:
            print("Неизвестный пункт меню.")


if __name__ == "__main__":
    main()

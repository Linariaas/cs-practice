import numpy as np

# ---------- Задание 1. Создание векторов и матриц ----------
print("=== Задание 1 ===")
hours = np.arange(0, 22, 3)               # 0, 3, ..., 21 (конец 22 не входит)
line = np.linspace(0, 1, 5)               # 5 равноудалённых чисел от 0 до 1 включительно
zeros = np.zeros(6, dtype=int)            # 6 нулей целого типа
unknown_table = np.full((2, 3), -1)       # матрица (2, 3), заполненная -1
identity = np.eye(3)                      # единичная матрица 3x3

print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)

# ---------- Задание 2. Индексы и срезы в векторе ----------
print("\n=== Задание 2 ===")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2-5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("В обратном порядке:", hours[::-1])

# ---------- Задание 3. Строки и столбцы таблицы ----------
print("\n=== Задание 3 ===")
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])
print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)
print("2-я строка, 3-й столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
center = temperatures[0:2, 1:3]
print("Центральный фрагмент 2x2:\n", center)
print("Форма фрагмента:", center.shape)

# ---------- Задание 4. Прямоугольные срезы ----------
print("\n=== Задание 4 ===")
matrix = np.arange(1, 26).reshape(5, 5)
print("matrix:\n", matrix)

part = matrix[:3]
print("Первые три строки:\n", part)
print("shape:", part.shape)

part = matrix[-2:]
print("Последние две строки:\n", part)
print("shape:", part.shape)

part = matrix[:, :2]
print("Первые два столбца:\n", part)
print("shape:", part.shape)

part = matrix[1:4, 2:5]
print("Строки 1-3, столбцы 2-4:\n", part)
print("shape:", part.shape)

part = matrix[-2:, -2:]
print("Угловой блок 2x2 справа внизу:\n", part)
print("shape:", part.shape)

# ---------- Задание 5. Изменение массива с помощью срезов ----------
print("\n=== Задание 5 ===")
# Примеры из условия
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
print("vector:", vector)

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9
print("small_matrix:\n", small_matrix)

# Вектор
# Срез в NumPy - это не копия, а "окно" (view) на те же данные.
# Если изменить срез/массив без .copy(), изменится и исходный hours.
# .copy() создаёт независимый массив, поэтому hours остаётся прежним.
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1
print("changed_hours:", changed_hours)
print("hours (исходный):", hours)

# Матрица
changed_matrix = matrix.copy()
changed_matrix[1, :] = 0          # вся вторая строка -> нули
changed_matrix[:, -1] = -1        # последний столбец -> -1
changed_matrix[1:4, 1:4] = 100    # центральный блок 3x3 -> 100
print("Итоговая матрица:\n", changed_matrix)
print("Исходная матрица:\n", matrix)

# ---------- Задание 6. Изменение формы ----------
print("\n=== Задание 6 ===")
numbers = np.arange(12)           # числа от 0 до 11
table = numbers.reshape(3, 4)
transposed = table.T
print("numbers shape:", numbers.shape)
print("table shape:", table.shape)
print("transposed shape:", transposed.shape)

# reshape(3, 4) работает, потому что 3 * 4 = 12 - совпадает с числом элементов.
# reshape(5, 3) вызовет ошибку: 5 * 3 = 15 != 12, из 12 элементов
# нельзя собрать матрицу из 15 ячеек. Число элементов при reshape не меняется.
try:
    numbers.reshape(5, 3)
except ValueError as error:
    print("reshape(5, 3) -> ошибка:", error)

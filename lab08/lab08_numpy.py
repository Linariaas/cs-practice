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


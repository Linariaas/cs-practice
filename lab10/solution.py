import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    """Таблица формы (rows, columns) из чисел от 0 по порядку."""
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix: list[list[float]], row_start: int, row_stop: int,
              column_start: int, column_stop: int) -> list[list[float]]:
    """Прямоугольный фрагмент матрицы обычным срезом."""
    arr = np.array(matrix, dtype=float)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int,
                      column_start: int, column_stop: int,
                      value: float) -> list[list[float]]:
    """В независимой копии заменяет прямоугольный срез одним значением."""
    arr = np.array(matrix, dtype=float).copy()  # входная матрица не меняется
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    """Умножение матрицы на вектор через @."""
    return (np.array(matrix, dtype=float) @ np.array(vector, dtype=float)).tolist()


def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    """Матричное произведение left @ right."""
    return (np.array(left, dtype=float) @ np.array(right, dtype=float)).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    """Транспонирование: строки становятся столбцами."""
    return np.array(matrix, dtype=float).T.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    """Решает систему matrix @ x = vector через np.linalg.solve (без обратной матрицы)."""
    x = np.linalg.solve(np.array(matrix, dtype=float), np.array(vector, dtype=float))
    return np.round(x, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    """Среднее по последней оси тензора (например, RGB-каналы)."""
    return np.array(tensor, dtype=float).mean(axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    """Евклидово расстояние между двумя точками через np.linalg.norm."""
    diff = np.array(first, dtype=float) - np.array(second, dtype=float)
    return round(float(np.linalg.norm(diff)), 6)

def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    """Матричное произведение left @ right."""
    return (np.array(left, dtype=float) @ np.array(right, dtype=float)).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    """Транспонирование: строки становятся столбцами."""
    return np.array(matrix, dtype=float).T.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    """Решает систему matrix @ x = vector через np.linalg.solve (без обратной матрицы)."""
    x = np.linalg.solve(np.array(matrix, dtype=float), np.array(vector, dtype=float))
    return np.round(x, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    """Среднее по последней оси тензора (например, RGB-каналы)."""
    return np.array(tensor, dtype=float).mean(axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    """Евклидово расстояние между двумя точками через np.linalg.norm."""
    diff = np.array(first, dtype=float) - np.array(second, dtype=float)
    return round(float(np.linalg.norm(diff)), 6)

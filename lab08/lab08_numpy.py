import numpy as np


hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)

print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)


print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2–5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("В обратном порядке:", hours[::-1])


temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("Форма:", temperatures.shape)
print("Количество измерений:", temperatures.ndim)
print("Количество элементов:", temperatures.size)

print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0, :])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:", temperatures[:2, 1:])
print("Центральный фрагмент:\n", temperatures[:2, 1:3])



matrix = np.arange(1, 26).reshape(5, 5)

print("Исходная матрица:\n", matrix)

part1 = matrix[:3, :]
print("Первые три строки:\n", part1)
print("Форма:", part1.shape)

part2 = matrix[-2:, :]
print("Последние две строки:\n", part2)
print("Форма:", part2.shape)

part3 = matrix[:, :2]
print("Первые два столбца:\n", part3)
print("Форма:", part3.shape)

part4 = matrix[1:4, 2:5]
print("Фрагмент строк 1–3 и столбцов 2–4:\n", part4)
print("Форма:", part4.shape)

part5 = matrix[-2:, -2:]
print("Правый нижний блок 2x2:\n", part5)
print("Форма:", part5.shape)


vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
print("Изменённый vector:", vector)

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9
print("Изменённый small_matrix:\n", small_matrix)

changed_hours = hours.copy()

changed_hours[2:5] = 99
changed_hours[::2] = -1

print("Изменённый hours:", changed_hours)
print("Исходный hours:", hours)

changed_matrix = matrix.copy()

changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print("Изменённая матрица:\n", changed_matrix)
print("Исходная матрица:\n", matrix)


numbers = np.arange(12)

table = numbers.reshape(3, 4)

transposed = table.T

print("numbers:", numbers)
print("Форма numbers:", numbers.shape)

print("table:\n", table)
print("Форма table:", table.shape)

print("transposed:\n", transposed)
print("Форма transposed:", transposed.shape)


# .copy() создаёт независимую копию массива,
# поэтому исходный массив не изменяется.

# reshape(3, 4) работает, потому что 3 * 4 = 12.
# reshape(5, 3) вызовет ошибку, потому что 5 * 3 = 15.












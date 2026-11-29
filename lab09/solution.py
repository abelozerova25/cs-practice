import numpy as np

def make_hours() -> list[int]:
    'создаёт список часов с шагом 3'
    return np.arange(0, 22, 3).tolist()

def vector_report(values: list) -> dict:
    'возвращает отчёт по элементам вектора'
    arr = np.asarray(values)

    return {
        'third': float(arr[2]),
        'last': float(arr[-1]),
        'middle': arr[2:6].tolist(),
        'every_second': arr[::2].tolist(),
        'reversed': arr[::-1].tolist()
    }

def change_vector(values: list) -> list:
    'изменяет элементы вектора по заданным индексам'
    arr = np.asarray(values).copy()
    arr[2:5] = 99
    arr[::2] = -1

    return arr.tolist()

def cap_above(values: list, limit: float) -> list:
    'ограничивает значения вектора сверху заданным числом'
    arr = np.asarray(values).copy()
    arr[arr > limit] = limit

    return arr.tolist()

def celsius_to_fahrenheit(values: list) -> list:
    'переводит температуру из цельсия в фаренгейт'
    arr = np.asarray(values)

    return (arr * 9 / 5 + 32).tolist()
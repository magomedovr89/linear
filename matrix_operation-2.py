from pprint import pprint

a = [
        [-3, 4, 5],
        [2, -1, 0]
    ]

b = [
        [1, 2, 3],
        [0, 1, 2]
     ]

c = [
        [1, 2],
        [3, 4],
        [5, 6]
    ]

d = [
        [1, 3, 1],
        [2, 0, 4]
    ]


def size_matrix(lst: list[list[int]]) -> tuple[int, int]:
    m, n = 0, 0
    if lst:
        m = len(lst)
        if type(lst[0]) is list:
            n = len(lst[0])
            return m, n
        return 1, m
    return m, n


def is_size_equal(lst_1: list, lst_2:list) -> bool:
    return size_matrix(lst_1) == size_matrix(lst_2)


def summator_matrix(lst_1: list, lst_2: list) -> list:
    if is_size_equal(lst_1, lst_2):
        m, n = size_matrix(lst_1)
        res = []
        for row_index in range(m):
            temporary = []
            for col_index in range(n):
                temporary.append(lst_1[row_index][col_index] + lst_2[row_index][col_index])
            res.append(temporary)
    return res


def opposite_matrix(lst:list) -> list:
    m, n = size_matrix(lst)
    res = []
    for row_index in range(m):
        temporary = []
        for col_index in range(n):
            temporary.append(-lst[row_index][col_index])
        res.append(temporary)
    return res


def matrix_mult_number(lst:list, number: int) -> list:
    m, n = size_matrix(lst)
    res = []
    for row_index in range(m):
        temporary = []
        for col_index in range(n):
            temporary.append(number * lst[row_index][col_index])
        res.append(temporary)
    return res

def null_matrix(m:int =0, n:int =0) -> list:
    if m == n == 1:
        return [0]
    if m != 0 and n == 0:
        return [0] * m
    return [[0 for col in range(n)] for row in range(m)]


def transporation_matrix(lst: list) -> list:
    m, n = size_matrix(lst)
    res = null_matrix(n, m)
    for row_index in range(m):
        for col_index in range(n):
            res[col_index][row_index] = lst[row_index][col_index]
    return res

def is_size_equal_mult(lst_1: list, lst_2: list) -> bool:
    m, n = size_matrix(lst_1)
    k, p = size_matrix(lst_2)
    if n == k:
        return True
    return False


def mult_matrix(lst_1: list, lst_2: list) -> list:
    if is_size_equal_mult(lst_1, lst_2):
        m, n = size_matrix(lst_1)
        d, p = size_matrix(lst_2)
        res = null_matrix(m, p)
        for row_index in range(m):
            for col_index in range(p):
                res[row_index][col_index] = sum([lst_1[row_index][k] * lst_2[k][col_index] for k in range(n)])
        return res
    return "Ошибка: Матрицы нельзя умножать"


def ones_matrix(lst: list) -> list:
    m, n = size_matrix(lst)
    res = null_matrix(n, n)
    for index in range(n):
        res[index][index] = 1
    return res

e = [
        [2,  3, 4], # 1 0 0
        [4,  3, 2], # 0 1 0
        [2,  4, 3]  # 0 0 1
    ]

def print_matrix(lst):
    for row in lst:
        for col in row:
            print(col, end="\t")
        print()

def is_square_matrix(lst):
    return size_matrix(lst)[0] == size_matrix(lst)[1]

def union_square_matrix_and_ones_matrix(lst):
    m, n = size_matrix(lst)
    ones = ones_matrix(e)
    for row in range(n):
        lst[row] = lst[row] + ones[row]
    return lst

def inverse_matrix(lst):
    m, n = size_matrix(lst)
    if not is_square_matrix(lst):
        return "Это не квадратная матрица!!!!"
    union = union_square_matrix_and_ones_matrix(lst)
    for col in range(n):
        max_value = union[col][col]
        max_row = col
        for row in range(col + 1, m):
            if max_value < union[row][col]:
                max_value = union[row][col]
                max_row = row
        if col != max_row:
            union[col], union[max_row] = union[max_row], union[col]
        # Строчка с максимальным значением
        for index in range(len(union[col])):
            union[col][index] /= max_value
        # Приравнивание к нулю
        for row in range(m):
            if col != row:
                factor = union[row][col]
                for j in range(2 * n):
                    union[row][j] -= factor * union[col][j]
    inverse = [[round(number, 2) for number in row[n:]] for row in union]
    return inverse

r = [[1, 1, 1, 6],
     [2, -1, 3, 8],
     [-1, 4, 2, 10]]


def gausse_straight(lst):
    m, n = size_matrix(lst)
    for col in range(n):
        for row in range(m):
            # 0 0
            if col == row:
                if lst[row][col] == 0:
                    for r in range(row + 1, m):
                        t = lst[r][col]
                        if t != 0:
                            lst[r], lst[row] = lst[row], lst[r]
                            break
                value = lst[row][col]
                if value == 0:
                    return "Весь столбец нули"
            elif row > col:
                lst[row][col] = lst[row][col] - (lst[row][col] / value) * value
    return lst

def gause_reverse():
    pass
























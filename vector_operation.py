from random import randint
from math import exp

def dot(vec_a, vec_b):
    return sum(a * b for a, b in zip(vec_a, vec_b))

def mat_vec(matrix, vec):
    return [dot(row, vec) for row in matrix]

def add_vec(vec_a, vec_b):
    return [a + b for a, b in zip(vec_a, vec_b)]

def softmax(scores):
    max_s = max(scores) # 3
 
    exps = [exp(s - max_s) for s in scores]  # []
 
    total = sum(exps)

    return [e / total for e in exps]


def argmax(values):
    best_index = 0
    best_val = values[0]
    for index, value in enumerate(values):
        if value > best_val:
            best_val = value
            best_index = index
    return best_index



from random import randint
if __name__ == "__main__":
    a = [randint(-1, 1) for _ in range(784)]
    weights = [[randint(-1, 1) for _ in range(784)] for _ in range(10)]
    # print(weights)

    print(mat_vec(weights, a))

    print(argmax(mat_vec(weights, a)))
    print(softmax(mat_vec(weights, a)))
    
    print(f"строка добавлена Русланом чтобы показать изменения")

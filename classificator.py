from vector_operation import dot, mat_vec, add_vec, softmax, argmax
import random
import math

class MatrixClassifier:
    def __init__(self, num_features, num_classes, seed=42):
        rng = random.Random(seed)
        scale = 1.0 / math.sqrt(num_features)
        self.weights = [
            [rng.uniform(-scale, scale) for _ in range(num_features)]
            for _ in range(num_classes)
        ]
        self.bias = [0.0 for _ in range(num_classes)]


    def predict_scores(self, x):
        return add_vec(mat_vec(self.weights, x), self.bias)


    def predict(self, x):
        return argmax(self.predict_scores(x))


    def train_step(self, x, target_class, lr=0.1):
        scores = self.predict_scores(x)
        probs = softmax(scores)

        for c in range(len(self.weights)):
            target = 1.0 if c == target_class else 0.0
            grad = probs[c] - target
            for j in range(len(x)):
                self.weights[c][j] -= lr * grad * x[j]
            self.bias[c] -= lr * grad



import os

from main import create_data, files
train_x, train_y = create_data((os.listdir("mnist/train")))
test_x, test_y = create_data((os.listdir("mnist/test")), 1)


def run_mnist(epochs=3):
    # train_x, train_y = create_data((os.listdir("mnist/train")))
    # test_x, test_y = create_data((os.listdir("mnist/test")), 1)

    model = MatrixClassifier(num_features=784, num_classes=10, seed=1234)
    indices = list(range(len(train_x)))
    rng = random.Random(1234)

    for epoch in range(1, epochs + 1):
        rng.shuffle(indices)
        for idx in indices:
            model.train_step(train_x[idx], train_y[idx], lr=0.05)

        correct = sum(1 for x, y in zip(test_x, test_y) if model.predict(x) == y)
        acc = correct / len(test_y) * 100

        print(f"Эпоха {epoch}: точность на тесте MNIST = {acc:.2f}%")
    return model






model = run_mnist(3)




def render_weight_map(weights_row, rows, cols, cell_width=2, title=None):
    """
    Выводит строку матрицы весов в виде наглядной ASCII-карты.

    weights_row: список чисел длины rows * cols
    rows, cols: высота и ширина исходной матрицы (например, 28 и 28 для MNIST или 5 и 5 для демо)
    cell_width: сколько символов отводить на одну клетку (2 делает сетку ближе к квадрату в консоли)
    title: необязательный заголовок над картой
    """
    if len(weights_row) != rows * cols:
        raise ValueError(
            f"Ожидалось {rows * cols} весов для сетки {rows}x{cols}, получено {len(weights_row)}"
        )

    pos_chars = ["#", "#", "#", "#", "#"]
    neg_chars = [".", ".", ".", "."]

    max_abs = max((abs(w) for w in weights_row), default=0.0)
    # Порог «мертвой зоны» вокруг нуля, чтобы случайный шум не рябил
    deadzone = 0.18 * max_abs

    def weight_to_char(w):
        if max_abs == 0.0 or abs(w) <= deadzone:
            return " "
        ratio = (abs(w) - deadzone) / (max_abs - deadzone)
        # Прижимаем ratio к диапазону [0.0, 0.999999]
        ratio = max(0.0, min(0.999999, ratio))
        if w > 0:
            idx = int(ratio * len(pos_chars))
            return pos_chars[idx]
        idx = int(ratio * len(neg_chars))
        return neg_chars[idx]

    lines = []
    if title:
        lines.append(f"=== {title} (max |w| = {max_abs:.4f}) ===")

    border = "+" + "-" * (cols * cell_width) + "+"
    lines.append(border)

    for r in range(rows):
        row_cells = []
        start = r * cols
        for c in range(cols):
            ch = weight_to_char(weights_row[start + c])
            row_cells.append(ch * cell_width)
        lines.append("|" + "".join(row_cells) + "|")

    lines.append(border)
    lines.append("Легенда: [пробел] ~0 | .:+*# (+) | -=%@ (-)")
    return "\n".join(lines)



# Для MNIST (сетка 28x28, классы 0..9):
for digit in range(10):
    print(render_weight_map(model.weights[digit], rows=28, cols=28, cell_width=2, title=f"Веса цифры {digit}"))



def evaluate_classifier(model, test_x, test_y, num_classes=10, show_errors=5, rows=28, cols=28):
    """
    Выводит сводку по тестам, матрицу ошибок и примеры неверных предсказаний.
    """
    total = len(test_y)
    if total == 0:
        print("Тестовая выборка пуста.")
        return

    confusion = [[0 for _ in range(num_classes)] for _ in range(num_classes)]
    errors = []
    correct_total = 0

    for idx, (x, true_label) in enumerate(zip(test_x, test_y)):
        scores = model.predict_scores(x)
        probs = softmax(scores)
        pred = argmax(probs)

        confusion[true_label][pred] += 1
        if pred == true_label:
            correct_total += 1
        elif len(errors) < show_errors:
            errors.append((idx, true_label, pred, probs[pred], x))

    acc = correct_total / total * 100
    print(f"\n=== Результаты теста: {correct_total}/{total} ({acc:.2f}%) ===")

    # Точность по каждому классу (recall)
    print("\nТочность по цифрам:")
    for c in range(num_classes):
        class_total = sum(confusion[c])
        class_correct = confusion[c][c]
        class_acc = (class_correct / class_total * 100) if class_total else 0.0
        print(f"  цифра {c}: {class_correct}/{class_total} ({class_acc:.1f}%)")

    # Матрица ошибок: строки = истинный класс, столбцы = предсказание
    header = "ист\\пред | " + " ".join(f"{c:>3}" for c in range(num_classes))
    print("\nМатрица ошибок:")
    print(header)
    print("-" * len(header))
    for r in range(num_classes):
        row_str = " ".join(f"{confusion[r][c]:>3}" for c in range(num_classes))
        print(f"    {r}      | {row_str}")

    # Примеры ошибок
    if errors:
        print(f"\nПримеры ошибок (первые {len(errors)}):")
        for idx, true_label, pred, conf, x in errors:
            print(f"  #{idx}: ожидалось {true_label}, предсказано {pred} (уверенность {conf * 100:.1f}%)")
            chars = " .:-=+*#%@"
            for r in range(rows):
                line = "".join(
                    chars[min(len(chars) - 1, int(x[r * cols + c] * len(chars)))]
                    for c in range(cols)
                )
                print(f"    {line}")


evaluate_classifier(model, test_x, test_y, num_classes=10, show_errors=10, rows=28, cols=28)





import json


def save_model(model, filepath):
    """Сохраняет матрицу весов, смещения и метаданные в JSON."""
    num_classes = len(model.weights)
    num_features = len(model.weights[0]) if num_classes else 0

    payload = {
        "format": "matrix_classifier_v1",
        "num_classes": num_classes,
        "num_features": num_features,
        "bias": model.bias,
        "weights": model.weights,
    }
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False)


def load_model(filepath, classifier_cls):
    """Загружает модель из JSON и проверяет размерности."""
    with open(filepath, "r", encoding="utf-8") as f:
        payload = json.load(f)

    if payload.get("format") != "matrix_classifier_v1":
        raise ValueError("Неизвестный формат файла модели.")

    num_classes = payload["num_classes"]
    num_features = payload["num_features"]
    weights = payload["weights"]
    bias = payload["bias"]

    if len(weights) != num_classes or any(len(row) != num_features for row in weights):
        raise ValueError("Размерность матрицы весов не совпадает с метаданными.")
    if len(bias) != num_classes:
        raise ValueError("Длина вектора смещений не совпадает с num_classes.")

    model = classifier_cls(num_features=num_features, num_classes=num_classes)
    model.weights = weights
    model.bias = bias
    return model


# 1. Обучили и сохранили
save_model(model, "mnist_weights.json")

# 2. На следующем уроке загрузили без повторного обучения
restored = load_model("mnist_weights.json", MatrixClassifier)

# 3. Быстрая проверка, что предсказания совпадают
assert [model.predict(x) for x in test_x[:50]] == [restored.predict(x) for x in test_x[:50]]
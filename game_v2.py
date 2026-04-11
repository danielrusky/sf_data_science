"""Игра угадай число
Компьютер сам загадывает и сам угадывает число
"""
import numpy as np

def random_predict(number: int = 1) -> int:
    """Рандомно угадываем число"""
    count = 0
    while True:
        count += 1
        predict_number = np.random.randint(1, 101)  # предполагаемое число
        if number == predict_number:
            break  # выход из цикла если угадали
    return count

def score_game(random_predict) -> int:
    """За какое количество попыток в среднем за 1000 подходов угадывает наш алгоритм"""
    count_ls = []
    random_array = np.random.randint(1, 101, size=1000)  # список загаданных чисел

    for number in random_array:
        count_ls.append(random_predict(number))

    score = int(np.mean(count_ls))
    print(f"Ваш алгоритм угадывает число в среднем за: {score} попыток")
    return score

# Улучшенная версия функции угадывания с бинарным поиском
def binary_predict(number: int = 1) -> int:
    """Угадываем число с помощью бинарного поиска"""
    low, high = 1, 100
    count = 0

    while low <= high:
        count += 1
        predict_number = (low + high) // 2
        if predict_number == number:
            break
        elif predict_number < number:
            low = predict_number + 1
        else:
            high = predict_number - 1
    return count

if __name__ == "__main__":
    # Запуск с новым алгоритмом
    score_game(binary_predict)
 ###
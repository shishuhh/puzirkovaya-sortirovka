import random
import time

random.seed(42)

BASE = [random.randint(0, 9999) for _ in range(5000)]

DATA = {
    "A_random": BASE,
    "B_sorted": sorted(BASE),
    "C_reverse": sorted(BASE, reverse=True),
    "D_nearly": None,
    "E_dups": [random.randint(0, 49) for _ in range(5000)]
}

D = sorted(BASE)

for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i + 1] = D[i + 1], D[i]

DATA["D_nearly"] = D

# 1

def bubble_sort(a): # создает функцию которая принимает список чисел

    arr = a.copy() # созд копию исходного списка чтобы не изменять ориг

    cmp_count = 0  # колво сравненй чисел
    swap_count = 0 # колво  перстановок чисел

    n = len(arr) # опр колво элементов в списке

    for i in range(n - 1): # запускает внешний цикл который опр колво проходов по списку
        for j in range(n - 1 - i): # запускает внутр цикл который сравнивает сосед элементы

            cmp_count += 1 # увеличивает счетчик сравнений на единицу

            if arr[j] > arr[j + 1]: # проверяет правильно ли расположены два соседних числа
                arr[j], arr[j + 1] = arr[j + 1], arr[j] # если первое больше второгго меняем местами
                swap_count += 1 # увел колво обменов на единицу

    return arr, cmp_count, swap_count # возврат резов

# 2  модификация 1 ранний выход

def bubble_sort_early(a): # созд улучш версию пуз сорт
    # созд копию списка счетчики и определяет его длину
    arr = a.copy()
    cmp_count = 0
    swap_count = 0
    n = len(arr)

    for i in range(n - 1): # запускает проходы по списку

        swapped = False # созд переменную которрая показ были ли обмены во время прохода

        for j in range(n - 1 - i): # сравнивает сосед элементы

            cmp_count += 1 # считает каждое сравнение

            if arr[j] > arr[j + 1]: # провер нужно ли менять элементы местами
                # меняет элементы местами,увел счетчик обменов и отмечает что обмен произошел
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap_count += 1
                swapped = True

        if not swapped:
            break # если за весь проход не было ни одного обмена сортировка прекращается 

    return arr, cmp_count, swap_count # возврат резов

# 3 модификация 2 граница последнего обмена

def bubble_sort_boundary(a):
    # созд копию списка и счетчики операций
    arr = a.copy()
    cmp_count = 0
    swap_count = 0

    end = len(arr) - 1 # уст начальную границу прохода- последний индекс списка

    while end > 0: # запуск цикла пока остаются элементы которые нужно проверять

        last_swap = 0 # запоминает позицию последнего обмена

        for j in range(end): # проверяет эдеменры только до установ границы

            cmp_count += 1 # считает сравнения

            if arr[j] > arr[j + 1]: # проверяет нужно ли поменять сосед элементы
                # меняет элементы местами, увел счетчик обменов и запоминает позицию послд элемента
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap_count += 1
                last_swap = j

        end = last_swap # сокращает границу  сл прохода

    return arr, cmp_count, swap_count # возврат резов

# 4 проверка всех наборов

def main(): # созд гл функцию программы в ней запускаются проверки и эксперименты

    print("ПРОВЕРКА ПРАВИЛЬНОСТИ СОРТИРОВКИ")

    for name, values in DATA.items(): # перебирает все пять наборов данных

        result, cmp_count, swap_count = bubble_sort(values) # запускает баз сорт и получ три реза

        print("\nНабор:", name) 
        print("Правильно отсортирован:", result == sorted(values))
        print("Сравнения:", cmp_count)
        print("Обмены:", swap_count)

   # 5 сравнение трех версий

    print("\n\nСРАВНЕНИЕ ТРЁХ ВЕРСИЙ СОРТИРОВКИ")

    print("-" * 90) # рисует горизонт линию из 90 символов

    print(
        f"{'Набор':<12}"
        f"{'Версия':<20}"
        f"{'Сравнения':<15}"
        f"{'Обмены':<15}"
        f"{'Время (сек)':<15}"
    ) # созд заголовки таблицы числа после двоеточия задают ширину столбцов

    print("-" * 90)

    for name, values in DATA.items(): # последовательно перебирает пятьь элементов

        expected = sorted(values) # созд прав отсорт рез для проверки

        # базовая сортировка
        start = time.perf_counter()
        result1, cmp1, swap1 = bubble_sort(values)
        time1 = time.perf_counter() - start

        # ранний выход
        start = time.perf_counter()
        result2, cmp2, swap2 = bubble_sort_early(values)
        time2 = time.perf_counter() - start

        # граница последнего обмена
        start = time.perf_counter()
        result3, cmp3, swap3 = bubble_sort_boundary(values)
        time3 = time.perf_counter() - start

        print(
            f"{name:<12}"
            f"{'Базовая':<20}"
            f"{cmp1:<15}"
            f"{swap1:<15}"
            f"{time1:<15.4f}"
        )

        print(
            f"{'':<12}"
            f"{'Ранний выход':<20}"
            f"{cmp2:<15}"
            f"{swap2:<15}"
            f"{time2:<15.4f}"
        )

        print(
            f"{'':<12}"
            f"{'Граница обмена':<20}"
            f"{cmp3:<15}"
            f"{swap3:<15}"
            f"{time3:<15.4f}"
        )

        print("Все результаты правильные:",
              result1 == result2 == result3 == expected)
        print("-" * 90)

# 6 ожидаемое число сравнений
n = 5000 # задает размер списка

expected_comparisons = n * (n-1) // 2 # вычисляет ожид колво сравнений для баз пуз сорт С=n(n-1)/2

print("\nОЖИДАЕМОЕ ЧИСЛО СРАВНЕНИЙ")
print("Формула: n * (n-1) / 2")
print("Размер массива:", n)
print("Ожидаемое число сравнений:", expected_comparisons)
# 7 запуск программы
if __name__ == "__main__":
    main() # проверяет запущен ли фапйл непосредственно
def primes():
    """Бесконечный генератор простых чисел."""
    yield 2  # первое простое число
    candidates = 3   # дальше проверяем только нечётные числа

    while True:                   # бесконечный цикл
        is_prime = True
        # Проверяем делители только до корня из candidates
        d = 3
        while d * d <= candidates:
            if candidates % d == 0:
                is_prime = False
                break
            d += 2      # проверяем только нечётные делители
        if is_prime:
            yield candidates    # отдаём простое число и «замираем» до следующего запроса
        candidates += 2       # переходим к следующему нечётному


# запуск
gen = primes()
first_20 = [next(gen) for _ in range(20)]
print("Первые 20 простых чисел:")
print(first_20)
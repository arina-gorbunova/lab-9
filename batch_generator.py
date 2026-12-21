def batch_generator(iterable, size):
    """Лениво разбивает список на подсписки размера size."""
    if size <= 0:
        raise ValueError("Размер должен быть больше нуля")

    batch = [] 
    for item in iterable:
        batch.append(item)
        if len(batch) == size: # добавляем элементы в подсписок, пока 
            yield batch
            batch = []  # начинаем новую порцию

# Пример использования
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for chunk in batch_generator(data, 3):
    print(chunk)
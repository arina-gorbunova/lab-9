# Найти самое часто повторяющееся слово

text = "Кот увидел кота, и этот кот был очень похож на того кота," \
"который вчера украл у кота рыбу. Кот подумал, что кот, укравший рыбу у кота," \
" — не самый честный кот. Но кот всё равно уважал кота, ведь каждый кот иногда бывает котом."

# очистка и разбиение
words = text.lower().replace('.', '').split()

# через словарь
word_freq1 = {word: words.count(word) for word in set(words)}

# через цикл
word_freq2 = {}
for word in words:
    word_freq2[word] = word_freq2.get(word, 0) + 1

# поиск максимума
most_common1 = max(word_freq1, key=word_freq1.get)
most_common2 = max(word_freq2, key=word_freq2.get)

# вывод результата
print("Через словарь:")
print(f"Словарь частот: {word_freq1}")
print(f"Самое частое: {most_common1} ({word_freq1[most_common1]} раз)")

print("\n""Через цикл:")
print(f"Словарь частот: {word_freq2}")
print(f"Самое частое: {most_common2} ({word_freq2[most_common2]} раз)")

import re
import csv
from collections import Counter

# 1. Зчитування текстового файлу
filename = "book.txt"

try:
    with open(filename, "r", encoding="utf-8-sig") as file:
        text = file.read()

except FileNotFoundError:
    print("Помилка: файл не знайдено!")
    exit()

# 2. Виділення всіх слів із тексту
words = re.findall(
    r"[^\W\d_]+(?:['’\-][^\W\d_]+)*",
    text.lower(),
    flags=re.UNICODE
)

# 3. Підрахунок частоти кожного слова
word_stats = Counter(words)

# 4. Загальна статистика
total_words = len(words)
unique_words = len(word_stats)

print("\n========== СТАТИСТИКА ТЕКСТУ ==========")
print("Загальна кількість слів:", total_words)
print("Кількість унікальних слів:", unique_words)

# 5. Виведення всіх слів та їх кількості
print("\nЧастота використання слів:\n")

for word, count in word_stats.most_common():
    print(f"{word}: {count}")

# 6. Виведення 10 найчастіших слів
print("\n========== ТОП-10 СЛІВ ==========")

for word, count in word_stats.most_common(10):
    print(f"{word}: {count}")

# 7. Збереження результатів у CSV-файл
with open("word_statistics.csv", "w",
          newline="", encoding="utf-8-sig") as file:

    writer = csv.writer(file)
    writer.writerow(["Слово", "Кількість"])

    for word, count in word_stats.most_common():
        writer.writerow([word, count])

print("\nРезультати збережено у файл word_statistics.csv")

# 8. Збереження загальної статистики
with open("statistics.txt", "w", encoding="utf-8") as file:
    file.write("Статистика текстового файлу\n")
    file.write(f"Загальна кількість слів: {total_words}\n")
    file.write(f"Кількість унікальних слів: {unique_words}\n")

print("Загальну статистику збережено у statistics.txt")

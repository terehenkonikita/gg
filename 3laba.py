import sys
from collections import Counter


# 1. Этап инициализации (до 1 минуты)
def load_dictionary(filename):
    processed_dict = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                word = line.strip().lower()
                if word.isalpha():  # берем только реальные слова
                    # Сохраняем: (само слово, его длина, Counter букв)
                    processed_dict.append((word, len(word), Counter(word)))
    except FileNotFoundError:
        print(f"Ошибка: файл {filename} не найден!")
    return processed_dict


# 2. Этап быстрого поиска (до 2 секунд)
def find_words(source_word, processed_dict):
    source_counter = Counter(source_word.lower())
    result = []

    for word, length, word_counter in processed_dict:
        # Быстрая проверка: если слово длиннее исходного, его точно нельзя составить
        if length > len(source_word):
            continue

        # Проверяем, хватает ли букв для составления слова
        can_make = True
        for letter, count in word_counter.items():
            if source_counter[letter] < count:
                can_make = False
                break

        if can_make:
            result.append(word)

    # Сортируем по убыванию длины
    result.sort(key=len, reverse=True)
    return result


def main():
    # Инициализация (загружаем словарь)
    # Замените 'words.txt' на путь к вашему файлу со словарем
    dict_file = "words.txt"
    print("Инициализация словаря...")
    dictionary = load_dictionary(dict_file)
    print(f"Загружено слов: {len(dictionary)}")

    # Основной цикл для обработки запросов
    print("\nВведите исходное слово (или 'exit' для выхода):")
    for line in sys.stdin:
        source = line.strip()
        if not source or source.lower() == "exit":
            break

        # Сам поиск, работающий мгновенно
        found = find_words(source, dictionary)

        print(f"Найдено слов: {len(found)}")
        for w in found:
            print(w)
        print("\nВведите следующее слово:")


if __name__ == "__main__":
    main()

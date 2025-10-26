"""
5.1	Запустить программу Visual Studio;
5.2	Разработать программу выполняющую функцию зашифровывания методом «Атба́ш». Выполнить замену каждой буквы исходного текста на «симметричную» ей букву алфавита. Пример для Кириллицы:
5.3	Разработать программу выполняющую функцию расшифровывания;
5.4	Условие: Ваш алфавит – это номер по списку + 10, слово - произвольно;
5.5	Условие для получения 3: Ввести все записи статически (то есть задано сразу всё (алфавит, слово), его не вводит пользователь);
5.6	Условие для получения 4: Все что на тройку + ответвление в виде выбора для пользователя ввода алфавита с консоли (клавиатуры) и слово;
5.7	Условие для получения 5: Все что на прошлые оценки + проверки на дурака;
5.8	Составить отчет по проделанной работе.
"""

INPUT_ALPHABET: list = []
INPUT_KEY: str = ""
INPUT_WORLD: str = ""


def input_alphabet():
    global INPUT_ALPHABET
    print("Введите буквы для создания алфавита.")
    print("Можно вводить сразу несколько через пробел (например: a b c d),")
    print("или по одной букве. Чтобы закончить, напишите stop.\n")

    while True:
        alphabet = input("Введите букву или несколько букв: ").strip()

        if alphabet.lower() == "stop":
            break

        if " " in alphabet:
            letters = alphabet.split()
            for letter in letters:
                if letter.isalpha() and len(letter) == 1:
                    if letter not in INPUT_ALPHABET:
                        INPUT_ALPHABET.append(letter)
                        print(f"Добавлена буква - {letter}")
                    else:
                        print(f"Буква {letter} уже есть в алфавите")
                else:
                    print(f"'{letter}' — некорректный ввод, пропущено")
            break

        elif alphabet.isalpha() and len(alphabet) > 1:
            valid_letters = [l for l in list(alphabet) if l.isalpha()]

            if not valid_letters:
                print("Ввод содержит недопустимые символы. Попробуйте ещё раз.")
                continue

            for letter in valid_letters:
                if letter not in INPUT_ALPHABET:
                    INPUT_ALPHABET.append(letter)

            break

        elif alphabet.isalpha() and len(alphabet) == 1:
            if alphabet in INPUT_ALPHABET:
                print("Буква уже имеется в алфавите")
            else:
                INPUT_ALPHABET.append(alphabet)
                print(f"Добавлена буква - {alphabet}")

        else:
            print("Неверный ввод буквы для алфавита")

    print(f"\nАлфавит составлен: {' '.join(sorted(INPUT_ALPHABET))}")


def input_number():
    global INPUT_KEY

    INPUT_KEY = input("Введите ключ для шифрования: ")


def input_world():
    global INPUT_WORLD

    while True:
        world = input("Введите слово: ")

        if len(world) > 0 and isinstance(world, str):
            INPUT_WORLD = world
            break

    print(f"Установлено слово - {INPUT_WORLD}")


def encryption_word(word: str, key: str):
    LEN_ALPHABET = len(INPUT_ALPHABET)
    char_to_idx = {ch: i for i, ch in enumerate(INPUT_ALPHABET)}
    idx_to_char = {i: ch for i, ch in enumerate(INPUT_ALPHABET)}

    encrypted = ""
    for i, letter in enumerate(word):

        if letter not in char_to_idx:
            raise ValueError(f"Символ '{letter}' отсутствует в алфавите")

        P_i = char_to_idx[letter]
        K_i = char_to_idx[key[i % len(key)]]
        C_i = (P_i + K_i) % LEN_ALPHABET
        encrypted += idx_to_char[C_i]
    return encrypted


def decrypted_word(encrypted: str, key: str):
    LEN_ALPHABET = len(INPUT_ALPHABET)
    char_to_idx = {ch: i for i, ch in enumerate(INPUT_ALPHABET)}
    idx_to_char = {i: ch for i, ch in enumerate(INPUT_ALPHABET)}

    decrypted = ""
    for i, letter in enumerate(encrypted):

        if letter not in char_to_idx:
            raise ValueError(f"Символ '{letter}' отсутствует в алфавите")

        C_i = char_to_idx[letter]
        K_i = char_to_idx[key[i % len(key)]]
        P_i = (C_i + LEN_ALPHABET - K_i) % LEN_ALPHABET
        decrypted += idx_to_char[P_i]
    return decrypted


def crypted_alphabet(key: str):
    default_alphabet = {}
    crypted_alphbet = {}

    INPUT_ALPHABET.sort()
    LEN_ALPHABET = len(INPUT_ALPHABET)

    for idx, char in enumerate(INPUT_ALPHABET):
        default_alphabet[char] = idx

    for idx, letter in enumerate(INPUT_ALPHABET):
        if letter not in INPUT_ALPHABET:
            raise ValueError(f"Символ '{letter}' отсутствует в алфавите")

        k = key[idx % len(key)]
        if k not in INPUT_ALPHABET:
            raise ValueError(f"Символ ключа '{k}' отсутствует в алфавите")

        P_i = default_alphabet[letter]
        K_i = default_alphabet[k]

        C_i = (P_i + K_i) % LEN_ALPHABET

        crypted_alphbet[letter] = INPUT_ALPHABET[C_i]

    return default_alphabet, crypted_alphbet

def main():
    input_alphabet()
    input_number()
    input_world()

    default_alph, crypted_dict = crypted_alphabet(INPUT_KEY)

    encrypted_word = encryption_word(INPUT_WORLD, INPUT_KEY)

    decrypted_word_text = decrypted_word(encrypted_word, INPUT_KEY)

    print(f"Слово: {INPUT_WORLD} \n"
          f"Ключ: {INPUT_KEY} \n"
          f"Алфавит: {''.join(INPUT_ALPHABET)} \n"
          f"======================================\n"
          f"Шифрованный словарь: {crypted_dict}\n"
          f"=======================================\n"
          f"Шифрованное слово: {encrypted_word}\n"
          f"Расшифрованное слово: {decrypted_word_text}")


if __name__ == "__main__":
    main()

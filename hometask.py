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

INPUT_ALPHABET = []
INPUT_KEY = 0
INPUT_WORLD = ""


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

    while True:
        number = input("Введите число: ")

        try:
            number = int(number)
        except Exception as err:
            print(f"Неверное число ввода - {err}")
            break

        if isinstance(number, int):
            INPUT_KEY = int(number)
            break
        else:
            print("Неверное число, число должно быть целым (int)")

    print(f"Установлен ключ = {INPUT_KEY}")


def input_world():
    global INPUT_WORLD

    while True:
        world = input("Введите слово: ")

        if len(world) > 0 and isinstance(world, str):
            INPUT_WORLD = world
            break

    print(f"Установлено слово - {INPUT_WORLD}")


def encryption_world(world: str):
    crypted_alphabet, encrypted_alphabet = decrypt_alphabet()
    encrypted_world = ""

    for letter in world:
        if letter not in crypted_alphabet:
            raise f"символа: {letter} нету в {crypted_alphabet}"

        encrypted_world += crypted_alphabet[letter]


    return encrypted_world


def decrypted_world(encrypted_world: str):
    crypted_alphabet, encrypted_alphabet = decrypt_alphabet()
    decrypt_world = ""

    for letter in encrypted_world:
        if letter not in encrypted_alphabet:
            raise f"символа: {letter} нету в {encrypted_alphabet}"

        decrypt_world += encrypted_alphabet[letter]

    return decrypt_world


def decrypt_alphabet(step: int = 10):
    crypted_alphabet = {}
    decrypted_alphabet = {}

    for char in INPUT_ALPHABET:
        shifted_index = (INPUT_ALPHABET.index(char) + step) % len(INPUT_ALPHABET)
        crypted_alphabet[char] = INPUT_ALPHABET[shifted_index]

    for key, value in crypted_alphabet.items():
        decrypted_alphabet[value] = key


    return crypted_alphabet, decrypted_alphabet


def main():
    input_alphabet()
    input_number()
    input_world()


    crypt_alph, decrypt_alh = decrypt_alphabet()
    encr_wrld = encryption_world(INPUT_WORLD)
    decr_wrld = decrypted_world(encr_wrld)

    print(f"Слово: {INPUT_WORLD} \n"
          f"Ключ: {INPUT_KEY} \n"
          f"Алфавит: {"".join(INPUT_ALPHABET)} \n"
          f"======================================\n"
          f"Шифрованный алфавит: {crypt_alph}\n"
          f"Дешифрованный алфавит: {decrypt_alh} \n"
          f"=======================================\n"
          f"Шифрованное слово: {encr_wrld}\n"
          f"Расшифрованное слово: {decr_wrld}")


if __name__ == "__main__":
    main()

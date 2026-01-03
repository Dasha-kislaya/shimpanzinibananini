import string

# алфавиты
# английский
ENG_LOWER = string.ascii_lowercase
ENG_UPPER = string.ascii_uppercase
# русский
RUS_LOWER = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
RUS_UPPER = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"

# объединяем для удобстваа
ALPHABETS = [ENG_LOWER, ENG_UPPER, RUS_LOWER, RUS_UPPER]


# базовый дескриптор
class BaseCipherDescriptor:

    def __set_name__(self, owner, name):
        self.public_name = name
        self.private_name = '_' + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__.get(self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise ValueError("Шифровать можно только строки")

        # шифруем текст
        encrypted_value = self.transform(value)
        # сохраняем шифрованый текст в переменную
        instance.__dict__[self.private_name] = encrypted_value

    def transform(self, text):
        result = []
        for char in text:
            processed = False
            for alphabet in ALPHABETS:
                if char in alphabet:
                    result.append(self.process_char(char, alphabet))
                    processed = True
                    break
            # если символ не найден ни в одном алфавите
            if not processed:
                result.append(char)
        return "".join(result)

    def process_char(self, char, key=None):
        raise NotImplementedError


# реализуем

class Caesar(BaseCipherDescriptor):

    def __init__(self, shift=3):
        self.shift = shift

    def process_char(self, char, alphabet):
        current_index = alphabet.index(char)
        new_index = (current_index + self.shift) % len(alphabet)
        return alphabet[new_index]


class Atbash(BaseCipherDescriptor):

    def process_char(self, char, alphabet):
        current_index = alphabet.index(char)
        new_index = len(alphabet) - 1 - current_index
        return alphabet[new_index]


# класс использующий дескрипторы

class CipherMachine:
    # шифр Цезаря
    caesar_encrypt = Caesar(shift=3)

    # дешифровка
    caesar_decrypt = Caesar(shift=-3)

    # шифр атбаш
    atbash = Atbash()

# проверяем
if __name__ == "__main__":
    machine = CipherMachine()

    text_to_process = "I love computer science, Я люблю информатику"
    print(f"Исходный текст: {text_to_process}")
    print("-" * 30)

    # шифр Цезаря
    machine.caesar_encrypt = text_to_process
    encrypted_caesar = machine.caesar_encrypt
    print(f"Цезарь Зашифровано:   {encrypted_caesar}")

    # дешифровка
    machine.caesar_decrypt = encrypted_caesar
    decrypted_caesar = machine.caesar_decrypt
    print(f"Цезарь Расшифровано:  {decrypted_caesar}")

    print("-" * 30)

    # шифр Атбаш
    machine.atbash = text_to_process
    encrypted_atbash = machine.atbash
    print(f"Атбаш  Зашифровано:   {encrypted_atbash}")

    # дешифровка Атбаш
    machine.atbash = encrypted_atbash
    decrypted_atbash = machine.atbash
    print(f"Атбаш  Расшифровано:  {decrypted_atbash}")
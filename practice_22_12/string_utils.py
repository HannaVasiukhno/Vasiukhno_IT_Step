def del_punctuation_marks(word: str) -> str:
    signs = ",.?!;:"
    result = ""
    for char in word:
        if char not in signs:
            result += char
    return result


def count_vowels(word: str) -> int:
    vowels = "аеєиіїоуюяАЕЄИІЇОУЮЯ"
    count = 0
    for char in word:
        if char in vowels:
            count += 1
    return count


def if_palindrome(word: str) -> bool:
    word_temp = word.lower().strip()
    word_temp = word_temp[::-1]
    if word_temp == word_temp[::-1]:
        return True
    else:
        return False


if __name__ == "__main__":
    check_str = del_punctuation_marks("Привіт! Як справи? Добре, добре; Слухай: Бувай.")
    print(check_str)

    check_str = count_vowels("Привіт! Як справи? Добре, добре; Слухай: Бувай.")
    print(check_str)

    check_str = if_palindrome("Око ")
    print(check_str)

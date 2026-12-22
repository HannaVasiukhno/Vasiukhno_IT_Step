import string_utils


def word_analysis(word: str) -> str:
    print("В тексті ", string_utils.count_vowels(word), "голосних")
    if string_utils.if_palindrome(word):
        print("Це поліндром")
    else:
        print("Це не поліндром")
    return string_utils.del_punctuation_marks(word)


test = word_analysis("Привіт! Як справи? Добре, добре; Слухай: Бувай.")
print(test)

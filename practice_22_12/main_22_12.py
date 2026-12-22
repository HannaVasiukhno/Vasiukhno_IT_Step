import string_utils
from task_3 import create_snowflake


def word_analysis(word: str) -> str:
    print("В тексті ", string_utils.count_vowels(word), "голосних")
    if string_utils.if_palindrome(word):
        print("Це поліндром")
    else:
        print("Це не поліндром")
    return string_utils.del_punctuation_marks(word)


test = word_analysis("Привіт! Як справи? Добре, добре; Слухай: Бувай.")
print(test)

create_snowflake(style="diamond", color="green", background=None)

create_snowflake(filename="snowflake1.png", background="white", style="lace", color="grey")

create_snowflake(filename="snowflake2.png", background="blue", style="fern", color="yellow")

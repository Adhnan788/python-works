def is_pangram_text(text):
    ALPHABETS="abcdefghijklmnopqrst" \
    "uvwxyz"

    is_pangram = True
    for al in ALPHABETS:
        if al not in text:
            is_pangram=False
            break
    return is_pangram
print(is_pangram_text("hello world"))
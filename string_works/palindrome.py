def is_palindrome(word):
    word=word.casefold()

    return word==word[::-1]
print(is_palindrome("madam"))

#pangram
#anagram
#palindrome
#kangaroo word
#longest subsquent palindrome is given string
#merge string
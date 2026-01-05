def is_anagram(word1,word2):

    srtw1=sorted(word1)
    srtw2=sorted(word2)

    return srtw1==srtw2

print(is_anagram("act","cat"))
print(is_anagram("listen","silent"))


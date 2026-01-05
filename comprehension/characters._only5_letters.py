words="python programming is very interesting"
word_split=words.split()
wc=[w for w in word_split if len(w)>5] #Q2
print(wc)
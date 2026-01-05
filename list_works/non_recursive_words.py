words=["hello","hai","hello","is"]

non_recursive_words=[]

for alpha in words:
    occ=words.count(alpha)
    if occ==1:
        non_recursive_words.append(alpha)

print(non_recursive_words)
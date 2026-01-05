words=["hello","hai","hello","is"]
recursive_words=[]

for alpha in words:
    occ=words.count(alpha)
    if occ>1 and not alpha in recursive_words:
        recursive_words.append(alpha)

print(recursive_words)    

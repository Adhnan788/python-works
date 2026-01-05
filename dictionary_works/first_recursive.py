word="ABBAACCAC" #IMPORTANT
wc={}
for ch in word:
    if ch in wc:
        print(ch,"is the first recursive character")
        break
    else:
        wc[ch]=1
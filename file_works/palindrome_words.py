file_path="decision_making\\file_works.py\\words.txt"
fr=open(file_path,"r")

for line in fr:
    line=line.rstrip("\n")
    word=line.replace(" ","")
    print(word)
file_path="decision_making\\file_works.py\\number.txt"
fr=open(file_path,"r")

for line in fr:
    line=line.rstrip("\n")
    print(line[::-1])
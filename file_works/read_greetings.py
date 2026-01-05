file_path="decision_making\\file_works.py\\greetings.txt"

fr=open(file_path,"r")
st=set()
for line in fr:
    st.add(line.rstrip("\n"))

print(st)
file_path="decision_making\\file_works.py\\years.txt"
fw=open(file_path,"w")
for year in range(1800,2025):
    fw.write(str(year)+"\n")
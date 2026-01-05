file_path="decision_making\\file_works.py\\years.txt"

fr=open(file_path,"r")
leap_years=[]

for line in fr:
    year=int(line.rstrip("\n"))
    if (year%100==0 and year%400==0) or (year%100!=0 and year%4==0):
        leap_years.append(year)
print(leap_years)

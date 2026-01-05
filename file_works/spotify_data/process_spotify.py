file_path="decision_making\\file_works.py\\spotify_data\\spotify_data clean.csv"

fr=open(file_path,"r")
print(fr)

import csv

reader =csv.DictReader(fr)
data=[row for row in reader]


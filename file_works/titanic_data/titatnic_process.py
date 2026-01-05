

file_path="decision_making\\file_works.py\\titanic_data\\tiatanic_dataset.csv"

fr = open(file_path,"r")

import csv


reader =csv.DictReader(fr)

data = [row for row in reader] #[{},{},{}]

"""
data=[
    {
        'PassengerId': '1', 'Survived': '0', 
        'Pclass': '3', 'Name': 'Braund, Mr. Owen Harris', 
        'Sex': 'male', 'Age': '22', 
        'SibSp': '1', 'Parch': '0',
        'Ticket': 'A/5 21171', 'Fare': '7.25', 
        'Cabin': '', 'Embarked': 'S'
    },

]

[{},{},{},{},{},{},{}]
"""


passengers_count = len(data)

# print("passenger_count=",passengers_count)

survived_unsurvived=[p.get("Survived") for p in data ]

# print("survived count=",survived_unsurvived.count("1"))
# print("unsurvived count=",survived_unsurvived.count("0"))

genders=[p.get("Sex") for p in data ]

# print("malecount",genders.count("male"))
# print("femalecount",genders.count("female"))

all_class=[p.get("Pclass") for p in data ]

class_count = {c:all_class.count(c) for c in all_class}

# print(class_count)

ages=[ int(p.get("Age")) for p in data if p.get("Age").isdigit()]


youngest_age=min(ages)

oldest_ae=max(ages)

you_p=[(p.get("Name"),p.get("Age")) for p in data if p.get("Age").isdigit() and int(p.get("Age"))==youngest_age]

print(you_p)


first_ten=data[:11]

first_ten_names=[p.get("Name") for p in first_ten]

# print(first_ten_names)

boarding_stations=[p.get("Embarked") for p in data if len(p.get("Embarked")) >0]

bc={s:boarding_stations.count(s) for s in boarding_stations}

print(bc)

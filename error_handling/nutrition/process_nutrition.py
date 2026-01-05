import csv

file_path="decision_making\\error_handling\\nutrition\\Food_Nutrition_Dataset.csv"

fr=open(file_path,"r",encoding="utf-8")

reader=csv.DictReader(fr)

data=[row for row in reader]

# to get list of food names
food_names=[f["food_name"] for f in data]
print(food_names)

# protien rich names 
protein_rich= {f["food_name"]:float(f["protein"]) for f in data}
print(protein_rich)

# iron rich
iron_rich= {f ["food_name"]: float(f["iron"] or 0)for f in data if float(f["iron"] or 0) >=1}
print(iron_rich)

#fat=0
fat_zero = [{"food": f["food_name"]} for f in data if float(f["fat"] or 0) == 0]
print(fat_zero)  


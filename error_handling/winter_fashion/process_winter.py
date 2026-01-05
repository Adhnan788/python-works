import csv

file_path="decision_making\\error_handling\\winter_fashion\\winter_fashion_trends.csv"

fr=open(file_path,"r",encoding="utf-8")

reader=csv.DictReader(fr)

data=[rows for rows in reader]

# print all unique categories

unique_categories = sorted({r["Category"] for r in data})
print(unique_categories)

#print all trending items

trending_items = [r for r in data if r["Trend_Status"] == "Trending"]
print(trending_items)

#print all items by categorized

category_count = dict({row["Category"]: sum(1 for r in data if r["Category"] == row["Category"])for row in data})
print(category_count)

#print all leather items

leather_items = [row for row in data if row["Material"] == "Leather"]
print(leather_items)

#print gender count

gender_count = dict({row["Gender"]: sum(1 for item in data if item["Gender"] == row["Gender"])for row in data})
print(gender_count)
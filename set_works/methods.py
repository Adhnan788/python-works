bharath_foods={"tea","coffee","battora","fruit meals","ghee roast","masala"}
pathans_foods={"tea","coffee","boost","fried-rice"}

all_foods=bharath_foods.union(pathans_foods)
print(all_foods)

common_foods=bharath_foods.intersection(pathans_foods)
print(common_foods)

bharath_unique_item=bharath_foods.difference(pathans_foods)
print(bharath_foods)

"""
subset
superset
symmetric difference

"""


set_a={100,200,300,400}
set_b={100,200,20}

print(set_a.issuperset(set_b))
print(set_b.issubset(set_a))

symm_diff=set_a.symmetric_difference(set_b)
print(symm_diff)

set_a.add(500)
print(set_a)
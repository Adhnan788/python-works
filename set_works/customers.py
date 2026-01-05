cart1={"milk","bread","eggs","butter"}
cart2={"bread","juice","eggs","cheese"}

both_customers=cart1.intersection(cart2)
print(both_customers)
only_customer1=cart1.difference(cart2)
print(only_customer1)                  #Q2 EXERCISES
only_customer2=cart2.difference(cart1)
print(only_customer2)
common_items=cart1.union(cart2)
print(common_items)
"""
def append(value)#Append object to the end of the list
def insert(index,value)

def pop(index=-1)
def remove(value)

def index(value)Return first index of value.
def count(value)Return number of occurrences of value.

def reverse()
def sort()

def copy()
"""


orders=["tea","coffee","dosa","biriyani","alfham","egg-roast"]
#         0       1      2         3

#orders.append("friedrice")
#print(orders)

#orders.insert(2,"upma")
#print(orders)

#orders.pop(2)
##print(orders)

#orders.remove("coffee")
#print(orders)

#pos=orders.index("dosa")
#print(pos)

#freq=orders.count("coffee")
#print(freq)

#orders.reverse()
#print(orders)

#orders.sort(reverse=True)
#print(orders)

adhnan_fvt_colors=["black","white","red"]
adhil_fvt_colors=adhnan_fvt_colors.copy()
adhil_fvt_colors[1]="yellow"

print("adhnan",adhnan_fvt_colors)
print("adhil",adhil_fvt_colors)
"""
def keys() returns all keys.
def values() returns all values.
def items() returns all keys and values.
def get(key,defaultvalue) returns the value for key if the key is in the dictinoary.
def pop(key) remove specified key and return the corresponding value.

"""
treasure={"box1":"gold",
          "box2":"silver",
          "box3":"daimond",
          "box4":"platinum"}

for k in treasure.keys():
    print("keys",k)

for v in treasure.values():
    print("values",v)

for k,v in treasure.items():
    print(k,v)

print(treasure.get("box10","empty box"))
print("task1")
print("task2")

treasure.pop("box2")
print(treasure)
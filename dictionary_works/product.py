product={"code":10,
         "title":"audi",
         "category":"sedan type car",
         "price":2000000,
         "avl_qty":2}
print(product["title"])

if "price" in product:
    print(product["price"])

else:
    print("key does not exist")

if "avl_qty" in product:
    product["avl_qty"]+=10

else:
    product["avl_qty"]=15

print(product)
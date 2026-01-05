menu_items={"tea":10,"coffee":15,
            "dosa":30,"biriyani":150,
            'icecream':50,"shawai":400}

#for k in menu_items.keys():
#    print(k)

#for k,v in menu_items.items():
#    print(k,v)

#for k,v in menu_items.items():
#    if v < 50:
#        print(k,v)

#fetch price of friedrice

#item_price=menu_items.get("shawai",0)
#print(item_price)

if "shawai" in menu_items:
    menu_items["shawai"]+=15
print(menu_items)
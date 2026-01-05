db_pin=1234
db_balance=23000

pin=int(input("enter the pin"))
if db_pin==pin:
    amount=int(input("enter amount"))
    if amount< db_balance:
        print("withdrawal sucessfull")
    else:
        print("insufficient balance")
else:
    print("incorrect pin")



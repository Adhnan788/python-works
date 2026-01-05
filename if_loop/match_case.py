option = int(input("press 1 for tea press 2 for coffee press 3 for without sugar"))

match option:

    case 1:
        print("you choose tea")

    case 2:
        print("you choose coffee")

    case 3:
        print("you choose without sugar")

    case _:
        print("invalid")
for i in range(4):
    for j in range(4):
        if i==0 or i==3 or j==0 or j==3:
            print("R", end="")
        else:                    #Q2
            print("S", end="")
    print()

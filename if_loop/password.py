db_password="luminar@123"
db_otp=1234

password=(input("enter a password"))
if db_password==password:    

    otp=int(input("enter otp"))
    if db_otp==otp:

        print("otp is correct")

    else:
        print("incorrect otp")
else:
    print("invalid password")



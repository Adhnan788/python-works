num1=int(input("enter number1"))
num2=int(input("enter number2"))

try:
    result=num1/num2
    print(result)

except Exception as e:
    num2=int(input("enter a number"))
    result=num1/num2
    print(result)

finally:
    print("sending text message....")
    print("sendind email....")
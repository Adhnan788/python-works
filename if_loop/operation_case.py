num1=int(input("enter number1"))
num2=int(input("enter number2"))

operation = input("enter operation you want to perfor + for add - sub * multi / for div")

match operation:
    case "+":
        print("addition result",num1+num2)

    case "-":
        print("sub result",num1-num2)
    
    case "*":
        print("multi result",num1*num2)

    case "/":
        print("div result",num1/num2)

    case "_":
        print("invalid")
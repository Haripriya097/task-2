while True:
    a=float(input("enter first number:"))
    op=input("enter operator(+,-,*,/):")
    b=float(input("enter second number:"))
    if op=="+":
        print("Result:",a+b)
    elif op=="-":
        print("Result:",a-b)
    elif op=="*":
        print("Result:",a*b)
    elif op=="/":
        print("Result:",a/b if b!=0 else "Error")
    else:
        print("Invalid operator")
    if input("Continue?(y/n):")!="y":
        break
num1 = float(input("enter your first num  "))
op = input("enter the operator    ")
num2 = float(input("enter your second num "))
if op == "+":
    print("num1+num2 =  ", num1 + num2)
elif op == "*":
    print("num1*num2 =   ", num1 * num2)
elif op == "/":
    print("num1/num2 =   ", num1 / num2)
elif op == "%":
    print("num1%num2 =   ", num1 % num2)
else:
    print("incorrect value")

num1 = float(input("enter first number: "))
operator = input("enter sign(+,-,*,/):")
num2 = float(input("enter second number: "))
if operator == "+":
    print("result", num1+num2)
elif operator == "-": 
    print("result", num1 -num2)
elif operator == "*":
    print("result", num1 *num2)
elif operator == "/":
    if num2 != 0:
        print("result",num1 /num2)
    else:
        print("number is not divisible")
else :
    print("invalid character")  




































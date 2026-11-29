a = int(input("Enter a Number: "))
b = int(input("Enter second Number: "))

if(b==0):
    raise ZeroDivisionError("Hey our program is not ment to divide number by zero")
else:
    print(f"The division a/b is {a/b}")
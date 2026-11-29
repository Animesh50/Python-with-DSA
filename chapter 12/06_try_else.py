try:
    a = int(input("Hey, Enter your Name: "))
    print(a)

except Exception as e:
    print(e)

else:
    print("I am inside else")


# This is execute only if the try was successful
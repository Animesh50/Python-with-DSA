try:
    a = int(input("Hey, Enter your Name: "))
    print(a)

except ValueError as v:
    print("Heyyy")
    print(v)
    
except Exception as e:
    print(e)
print("Thank you ")
def main():
    try:
        a = int(input("Hey, Enter your Name: "))
        print(a)
        return

    except Exception as e:
        print(e)
        return

    finally:
        print("I am inside else")

main()


# This is execute only if the try was successful
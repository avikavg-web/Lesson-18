while True:
    try:
        user = int(input("Enter your age"))
        if user < 0:
            print("Has to be more than 0")
        if user%2 == 0:
            print("It is even")
        else:
            print("It is odd")
    except ValueError:
        print("Invalid. Enter a number")
        
x = False
while not x:
    try:
        number = int(input("Enter a number: "))
        while number%2 == 0:
            print("Bye")
        else:
            x = True
    except ValueError:
        print("You did not enter a number")
    except ZeroDivisionError:
        print("Enter a number other than 0")


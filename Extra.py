try:
    age = int(input("How old are you"))
    if age < 18:
        print("You are not allowed to vote")
    else:
        print("You can vote")
    if age%2 == 0:
        print("It is a even number")
    else:
        print("no")
except ValueError:
    print("Enter a number")


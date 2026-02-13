try:
    number1, number2 = eval(input("Give me two numbers: "))
    number3 = number1//number2
    print(number3)
except ZeroDivisionError:
    print("Division by 0 is not allowed")
except SyntaxError:
    print("Comma is missing. Write number like 1, 2")
except:
    print("Wrong input")
else:
    print("No excpetion")
finally:
    print("It is finished")


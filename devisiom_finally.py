try:
    number1, number2 = eval((input("Please entet two numbers seperated by a comma: ")))
    result = number1 / number2
    print("result is", result)

except ZeroDivisionError:
    print("0 cant be devided by other numbers!")

except SyntaxError:
    print("please enter a comma, it has to be like this 1, 2")

except:
    print("wrong input")

else:
    print("no exeptions")

finally:
    print("this will print no matter what")
try:
  number = int(input("please enter a number"))
  print("the number is", number)
except ValueError as ex:
  print("invalid", ex)

#Prints Calculator
print("===== MY CALCULATOR =====")
#Choice of operation
choice = input("What is your Operation? ")
Operations_1 = "Add"
Operations_2 = "Subtract"
Operations_3 = "Multiply" 
Operations_4 = "Divide"
if choice not in ["Add","Subtract","Multiply","Divide"]:
   print("Wrong operation")
#Choice of first number test
number1 = None
number2 = None

while not number1:
   num_1 = input("What is your 1st number? ")
   try:
      number1 = int(num_1)
      print("Valid number")
   except ValueError:
      print("Invalid input! Enter a number.")
   except NameError:
      print("Invalid input! Enter a number.")

while not number2:
   #Choice of 2nd number
   num_2 = input("What is your 2nd number? ")
   try:
      number2 = int(num_2)
      print("Valid number")
   except ValueError:
      print("Invalid input! What is your number.")
   except NameError:
         print("Invalid input! Enter a number.")
#Depends on your choice of opertions

if choice == "Add":
   result = (number1 + number2)
   print("Answer:",result)
elif choice == "Subtract":
   result = (number1 - number2)
   print("Answer:",result)
elif choice == "Multiply":
   result = (number1 * number2)
   print("Answer:",result)
elif choice == "Divide":
   if number2 != 0:
      result = (number1 / number2)
   else:
      result = "Can't divide by zero."
   print("Answer:",result)
else:
   print("Error: Incorrect operation!")
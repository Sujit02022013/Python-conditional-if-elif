# Problem 1: 
# workingHours = float(input("Enter working hours: "))
# hourlyRate = float(input("Enter hourly rate: "))
# grossPay = workingHours * hourlyRate
# print("Gross Pay: ", grossPay)

# Problem 2: Multiplication or sum of two numbers
# firstNumber = float (input("First Number: "))
# secondNumber = float (input("Second Number: "))
# multiplication = firstNumber * secondNumber
# sum = firstNumber + secondNumber
# print("Multiplication: ", multiplication)
# print("Sum: ", sum)

# Problem 3: Area of circle
# pi = 3.14159
# Area of circle = πr²

# radius = float(input("Enter the radius of the circle: "))
# pi = 3.14159
# area = pi * radius * radius
# print("Area of the circle: ", area)



# Problem 4 : Reverse of string
# firstName = input("First Name: ")
# lastName = input("Last Name: ")
# fullName = firstName + " " + lastName
# reversedName = fullName [::-1]
# print("Reversed Name: ", reversedName)



# problem 5: Simple Calculator with Conditional Statements

# firstNumber = float(input("First Number: "))
# secondNumber = float(input("Second Number: "))
# action = input("Enter an action (+, -, *, /, **): ")
# if action == "+":
#     result = firstNumber + secondNumber
#     print("Result: ", result)
# elif action == "-":
#     result = firstNumber - secondNumber
#     print("Result: ", result)
# elif action == "*":
#     result = firstNumber * secondNumber
#     print("Result: ", result)
# elif action == "/":
#     if secondNumber != 0:
#         result = firstNumber / secondNumber
#         print("Result: ", result)
#     else:
#         print("Error: Division by zero is not allowed.")
# elif action == "**":
#     result = firstNumber ** secondNumber
#     print("Result: ", result)
# else:
#     print("Error: Invalid action.")
    

# Problem 6: Leap Year Checker
# Leap year is divisible by 4
# but not divisible by 100, unless it is also divisible by 400.
checkLeapYear = int(input("Enter a year: "))
if (checkLeapYear % 4 == 0 and checkLeapYear % 100 != 0) or (checkLeapYear % 400 == 0):
  print(f"{checkLeapYear} is a Leap Year.")
else:
  print(f"{checkLeapYear} is not a Leap Year.") 
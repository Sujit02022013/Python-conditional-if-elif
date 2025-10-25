#  1. Check if a Number is Positive, Negative, or Zero
# # input validation and conditional statements
# try:
#     number = float(input("Enter a number: "))
# except ValueError:
#     print("Invalid input. Please enter a numeric value.")
#     exit()

# if number > 0:
#     print("The number is positive.")
# elif number < 0:
#     print("The number is negative.")
# else:
#     print("The number is zero.")
    
# 2. Check if a Number is Even or Odd
# input validation with try - except block

# try:
#     number = int(input("Enter a number: "))
# except ValueError:
#     print("Invalid input. Please enter an interger value.")
#     exit()
# if number % 2 == 0:
#     print("The number is even.")
# else:
#     print("The number is odd.")

# 3. Find the Largest of Three Numbers
# input validation check with try -except block
# try:
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))
#     num3 = float(input("Enter third number: "))
# except ValueError:
#     print("Invalid input. Please enter numeric values")
#     exit()
# if (num1 >= num2) and (num1 >= num3):
#     print ("The largest number is:", num1)
# elif (num2 >= num1) and (num2 >= num3):
#     print("The largest number is:", num2)
# else:
#     print("The largest number is:", num3)

# Another approach using max function
# try:
#      num1 = float(input("Enter first number: "))
#      num2 = float(input("Enter second number: "))
#      num3 = float(input("Enter third number: "))
# except ValueError:
#     print("Invalid input. Please enter numeric values")
#     exit()
# largest = max(num1, num2, num3)
# print("The largest number is:", largest)

# 4. Check Leap Year
# leap year is divisible by 4 but not divisible by 100
# unless it is also divisible by 400.
# try:
#   year = int(input("Enter a year: "))
# except ValueError:
#   print("Invalid input. Please enter a valid year.")
#   exit()

# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#   print(f"{year} is a leap year.")
# else:
#   print(f"{year} is not a leap year.")

# 5. Grade Evaluation
# try:
#     marks = float(input("Enter the marks (0-100): "))
# except ValueError:
#     print("Invalid input. Please enter numeric values.")
#     exit()

# if not (0 <= marks <= 100):
#     print("Invalid marks. Please enter a value between 0 and 100.")
#     exit()
# if marks >= 90:
#     print ("Grade: A")
# elif marks >= 80:
#     print("Grade: B")
# elif marks >= 70:
#     print("Grade: C")
# elif marks >= 60:
#     print("Grade: D")
# elif marks >= 50:
#     print("Grade: E")
# else:
#     print("Grade: F")

# 6. Vowel or Consonant Check
# char = input ("Enter a single alphabet character: ").lower()
# if len(char) != 1 or not char.isalpha():
#     print("Invalid input. Please enter a single alphabet character.")
#     exit()
# if char in 'aeiou':
#     print(f"{char} is a vowel.")
# else:
#     print (f"{char} is a consonant.")

# 7. Simple Calculator
# try:
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))
# except ValueError:
#     print("Invalid input. Please enter a numeric value.")
#     exit()
# actionOperator = input("Enter an operator (+, -, *, /): ")
# if actionOperator not in ['+', '-', '*', '/']:
#     print("Invalid operator. Please enter one of +,-, *, /.")
#     exit()
# if actionOperator == '+':
#     result = num1 + num2
#     print(f"{num1} + {num2} = {result}")
# elif actionOperator == '-':
#     result = num1 - num2
#     print(f"{num1} - {num2} = {result}")
# elif actionOperator == '*':
#     result = num1 * num2
#     print(f"{num1} * {num2} = {result}")
# elif actionOperator == '/':
#     if num2 == 0:
#         print("Error: Division by zero is not allowed.")
#         exit()
#     result = num1 / num2
#     print(f"{num1} / {num2} = {result}")
# else:
#     print("An unexpected error occurred.")

# 8. Check a character is Uppercase, Lowercase, Digit, or Special Character
char = input ("Enter a character: ")
if len(char) !=1:
    print("Invalid input. Please enter a single character.")
    exit()
if char.isupper():
    print(f"{char} is an uppercase letter.")
elif char.islower():
    print(f"{char} is a lowercase letter.")
elif char.isdigit():
    print(f"{char} is a digit.")
else:
    print(f"{char} is a special character.")

# 9. Check a number is in range
try:
    number = float(input("Enter a number: "))
except ValueError:
    print("Invalid input. Please enter a numeric value.")
    exit()
lower_bound = 10
upper_bound = 100
if lower_bound <= number <= upper_bound:
    print(f"{number} is within the range of {lower_bound} and {upper_bound}.")
else:
    print(f"{number} is outside the range of {lower_bound} and {upper_bound}.")
# 10. Checking citizenship with voting eligibility
try:
    age = float(input("Enter your age: "))
except ValueError:
    print("Invalid input. Please enter a numeric value.")
    exit()
citizenship = input("Are you a citizen? (yes/no):").strip().lower()
if age >= 18:
    if citizenship == 'yes':
      print("You are eligible to vote.")
    else:
      print("You must be a citizen to vote.")
else:
    print("You are not eligible to vote due to age.")
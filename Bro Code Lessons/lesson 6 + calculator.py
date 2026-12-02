#if, elif, else

#Exercise 1
# age = int(input("Enter your age: "))

# if age >= 18:
#     print("You are old enough to vote")
# elif age < 18 and age >=0:
#     print("You are not old enough to vote")
# else:
#     print("You haven't been born yet.")

#Exercise 2
# food = input("Do you want to eat food? Y?N: ")

# if food == "Y":
#     print("You need to eat food")
# elif food == "N":
#     print("You still need to eat food")
# else:
#     print("Try again type only Y or N")

#Exercise 3
# name = input("What is your name? ")

# if name == "":
#     print("You did not  type your name!")
# else:
#     print(f"Hello {name}!")

#Exercise 4
# is_sale = True

# if is_sale:
#     print("Buy before it runs out of stock!")
# else:
#     print("It's not for sale!")

#Exercise 5
# is_online = True

# if is_online:
#     print("User is online!")
# else:
#     print("User is offline!")

#if/else calculator
# num1 = int(input("Enter first number: "))
# operator = input("Enter operator (+, -, /, *, **, //): ")
# num2 = int(input("Enter second number: "))

# if operator == "+":
#     print(num1 + num2)
# elif operator == "-":
#     print(num1 - num2)
# elif operator == "/":
#     print(num1 / num2)
# elif operator == "*":
#     print(num1 * num2)
# elif operator == "**":
#     print(num1 ** num2)
# elif operator == "//":
#     print(num1 // num2)
# else:
#     print("Invalid operator")

#Weight converter
# weight = int(input("Enter your weight: "))
# unit = (input("Kilograms or pounds? (K or L): "))
#
# if unit == "K":
#     weight *= 2.205
#     unit ="Lbs"
# elif unit == "L":
#     weight /= 2.205
#     unit ="Kgs"
# else:
#     print("Please enter a valid unit")
#
# print(f"Your weight is: {round(weight, 2)}{unit}")

#Temperature converter
# unit = input("Is this temperature in Celsius or Fahrenheit (C or F: ")
# temp = float(input("What is the temperature: "))

# if unit == "C":
#     temp = round(temp * 9 / 5 + 32, 1)
#     print(f"The temperature in Fahrenheit is: {temp}")
# elif unit == "F":
#     temp = round((temp - 32) * 5 / 9, 1)
#     print(f"The temperature in Celsius is: {temp}")
# else:
#     print(f"{unit} is not a valid unit")
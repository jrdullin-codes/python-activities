#While loop

#Example 1
# name = input("What is your name? ")
#
# while name == "":
#     print("You did not enter a name.")
#     name = input("What is your name? ")
# print("Hello, " + name + "!")

#Example 2
# age = int(input("Enter your age: "))

# while age < 0:
#     print("Your age cannot be negative.")
#     age = int(input("Enter your age: "))
# print("Your age is valid.")

# food = input("What food are you looking for? (q to quit): ")
# list_food = []
#
# while food != "q":
#     food = input("What food are you looking for? (q to quit): ")
#     list_food.append(food)
# if food == "q":
#     print(f"I see, so you like {list_food}.")
#     print("Do you want to eat with me?")

#Example 3
# num = int(input("Enter a number between 1-10: "))

# while num < 1 or num > 10:
#     print("You can only enter a number between 1-10!")
#     num = int(input("Enter a number between 1-10: "))
# print("Your number is", num)

#Compound interest calcu
# principle = 0
# rate = 0
# time = 0

# while True:
#     principle = float(input("Enter principal amount: "))
#     if principle <= 0:
#         print("Principle cannot be less than or equal to 0!")
#     else:
#         break

# while True:
#     rate = float(input("Enter the interest rate: "))
#     if rate <= 0:
#         print("Rate cannot be less than or equal to 0!")
#     else:
#         break

# while True:
#     time = float(input("Enter the time in years: "))
#     if time <= 0:
#         print("Time cannot be less than or equal to 0!")
#     else:
#         break

# A = principle * (1 + (rate / 100))**time

# print(f"Your balance after {time} years: P{A:,.2f}")

# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
#
# print()
# print("Addition is: ", num1 + num2)
# print("Subtraction is: ", num1 - num2)
# print("Multiplication is: ", num1 * num2)
# print("Division is: ", num1 / num2)
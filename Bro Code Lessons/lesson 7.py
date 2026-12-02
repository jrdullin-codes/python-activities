#Logical operators
# or = at least one condition must be True
# and = both conditions must be True
# not = inverts the condition (not False, not True)

#Example 1
# temp = 25
# is_raining = False
#
# if temp > 35 or is_raining:
#     print("The outdoor event is cancelled")
# else:
#     print("The outdoor event is still scheduled")

#Example 2
# temp = 20
# is_sunny = False

# if temp >= 8 and is_sunny:
#     print("It is Hot outside")
#     print("It is Sunny")
# elif temp <= 0 and is_sunny:
#     print("It is Cold outside")
#     print("It is Raining")
# elif 28 > temp > 0 and is_sunny:
#     print("It is warm outside")
#     print("It is Sunny")
# elif temp >= 8 and not is_sunny:
#     print("It is Cold outside")
#     print("It is Cloudy")
# elif temp <= 0 and not is_sunny:
#     print("It is Cold outside")
#     print("It is Cloudy")
# elif 28 > temp > 0 and not is_sunny:
#     print("It is Cold outside")
#     print("It is Cloudy")
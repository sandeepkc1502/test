# name = input("Please enter your name: ")
# age = int(input("How old are you, {}? ".format(name)))
# print(name + f" is {age} years old.")


day = "Saturday"
temperature = 30
raining = True

if day == "Saturday" and temperature >= 27 and not raining:
    print("Go swimming")
else:
    print("Learn Python")


# by default python compares 0 and empty strings to False.

name = input("Please enter your name: ")

if name:
    print("Hell0, {}".format(name))
else:
    print("Dont you have any name?")
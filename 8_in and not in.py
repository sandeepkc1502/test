# parrot = "Indian Blue"
# letter = input("Enter a character: ")
# if letter in parrot:
#     print("{} is there in {}.".format(letter, parrot))
# else:
#     print("I don't need that letter.")

# also casefold can be used to handle strings in lower case

activity = input("What do you want to do today? ")
if "cinema" not in activity.casefold():
    print("But I want to go to cinema.")
else:
    print("Yes, lets go to cinema.")


# name = input("Please enter your name: ")
# age = int(input("Enter your age, {}: ".format(name)))
#
# if 18 <= age < 31:
#     print("Welcome to the party, {}.".format(name))
# else:
#     print("Come again later.")
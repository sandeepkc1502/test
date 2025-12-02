# Formatted Strings:
# Can be used with python 3.6 onwards

name = input("Enter your name: ")
age = input(f"Enter your age, {name}: ")
# age = input("Enter your age, {}: ".format(name))
# name = "Sandeep Kumar"
# age = 30

print(f"{name} is {age} years old.")

print()

print(f"Pi is approximately {22/7:12.50f}")
pi = 22/7
print(f"Pi is approximately {pi:12.50f}")

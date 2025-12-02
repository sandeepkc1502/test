parrot = "Norwegian Blue"

# from the start of the string, counting starts from 0
# from the end of the string, counting starts from -1

print(len(parrot))

print(parrot[3])
print(parrot[-10])
print(parrot[-5])

print(parrot[0::])  # print complete string
print(parrot[4:9])  # print string starting from 4th place till 9th place
print(parrot[::-1])  # print string in reverse order
print(parrot[14::-1])

name = "Sandeep Kumar Chaudhary"
# 3rd number is the step size in below expressions
print(name[0:7:2])
print(name[8:14:2])
print(name[::2])

# Slicing Back:
letters = 'abcdefghijklmnopqrstuvwxyz'
print(letters[16:13:-1])
print(letters[4::-1])
print(letters[-1:-9:-1])

print("hello " + str(4))

print()
age = 30
print("My age is {0} years.".format(age))

print("There are {0} days in {1}, {2}, {3}, {4}, {5}, {6} and {7}."
      .format(31, "Jan", "Mar", "May", "Jul", "Aug", "Oct", "Dec"))

print("Jan: {2}, Feb: {0}, Mar: {2}, Apr: {1}, May: {2}, Jun: {1}, "
      "Jul: {2}, Aug: {2}, Sep: {1}, Oct: {2}, Nov: {1}, Dec: {2}".format(28, 30, 31))

print()

print("""Jan: {2}
Feb: {0}
Mar: {2}
Apr: {1}
May: {2}
Jun: {1}
Jul: {2}
Aug: {2}
Sep: {1}
Oct: {2}
Nov: {1}
Dec: {2}""".format(28, 30, 31))

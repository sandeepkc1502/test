for i in range(1, 16):
    print("No. {0} squared is {1} and cubed is {2}".format(i, i**2, i**3))

print()

# Defining width of the replacement variable
for i in range(1, 16):
    print("No. {0:2} squared is {1:3} and cubed is {2:4}".format(i, i**2, i**3))

print()

# Aligning the values
# < for left align
# > for right align
# ^ for center align
for i in range(1, 16):
    print("No. {0:<2} squared is {1:<3} and cubed is {2:<4}".format(i, i**2, i**3))

print()

for i in range(1, 16):
    print("No. {0:^2} squared is {1:^3} and cubed is {2:^4}".format(i, i**2, i**3))

print()

print("Pi is approximately {0}".format(22/7))
# prints with 15 decimal values
print("Pi is approximately {0:12}".format(22/7))
# since precision is more important so prints with 15 decimal values
print("Pi is approximately {0:12f}".format(22/7))
# prints with default 6 decimal digits
print("Pi is approximately {0:12.50f}".format(22/7))
# prints with 52 decimal digits since precision is more important
print("Pi is approximately {0:52.50f}".format(22/7))

print("Pi is approximately {0:62.50f}".format(22/7))
print("Pi is approximately {0:72.50f}".format(22/7))
print("Pi is approximately {0:<72.50f}".format(22/7))
print("Pi is approximately {0:<72.55f}".format(22/7))

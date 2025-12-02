number = "9,223;798'466 121/159;158,123"
separators = ""
onlyNum = ""

for char in number:
    if not char.isnumeric():
        if char not in separators:
            separators = separators + char
    else:
        onlyNum = onlyNum + char

print("Separators: {}".format(separators))
print("Digits: {}".format(onlyNum))


for i in range(0, 10, 2):
    print(i)
print()
for i in range(10, 0, -2):
    print(i)

# for i in range(1,11,5):
#     for j in range(1,11):
#         print(f"{i} {j:>2}'s are {i*j:>2}")
#     print("-" * 13)

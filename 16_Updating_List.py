states = ["UP", "MP", "Chandigarh", "Rajasthan", "Haryana", "Punjab"]
print(states)

states[2] = "Gujarat"
print(states)

list1 = list("aeioubcdfghjklmnpqrstvwxyz")
print(list1)

list2 = [*list1]
print(list2)
print(list2 is list1)
list2[0:5] = "vowels"
print(list2)
list2[0:6] = ["vowels"]
print(list2)

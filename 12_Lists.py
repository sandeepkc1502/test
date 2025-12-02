my_list = ["table", "laptop", "mouse", "mobile", "book"]

for item in my_list:
    print(item)

print()

print(my_list[3])
print(my_list[0:2])
print(my_list[-1])
new_list = my_list[::-1]
print(my_list, new_list)
print(my_list + new_list)

my_list += ["monitor"]
print(my_list)

a = b = my_list
a.append("charger")
print(b)
del b
print(a)

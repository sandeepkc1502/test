shopping_list = ["Milk", "Tomato", "Bread", "Butter", "Rice", "Wheat"]

item_to_find = "butter"
found_at = None

if item_to_find in shopping_list.:
    found_at = shopping_list.index(item_to_find)

if found_at is not None:
    print("{} found at: {}".format(item_to_find, found_at))
else:
    print("{} not found in shopping list.".format(item_to_find))


# for i in range(0, 21):
#     if i % 3 == 0 or i % 5 == 0:
#         continue
#     else:
#         print(i)

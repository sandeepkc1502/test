even = [2, 4, 6, 8]
odd = [1, 3, 5, 7, 9]

numbers = even + odd
print(numbers)

# creates a copy of original list
empty_list = sorted(numbers)
print(empty_list)
print(numbers)

# does not creates a copy of the original list
numbers.sort(reverse=True)
print(numbers)

names = ["Sandeep", "ravi", "rahul", "KG", "Dilil"]
sorted_names = sorted(names)
print(sorted_names)
sorted_names_another = sorted(names, key=str.casefold)
print(sorted_names_another)

# to get string in list form
new_list = list("672467382")
print(new_list)
another_list = list("fygeyfwgwqygd")
print(another_list)

digits = sorted("869137245")
print(digits)

alphabets = sorted("bdcefa")
print(alphabets)
alphabets.sort(reverse=True)
print(alphabets)

# copying list
more_chars = list(alphabets)
print(more_chars)
# another way of copying is by slicing
some_more = alphabets[:]
print(some_more)

# checking that the lists are not the same
print(more_chars is alphabets)
print("alphabets: {}\nmore_chars: {}".format(id(alphabets), id(more_chars)))
print(more_chars == alphabets)

# another way of copying
copy_list = alphabets.copy()
print(copy_list)
print(copy_list is alphabets)

fast_copy = [*alphabets]
print(fast_copy)

available_items = ["rajma", "chole", "daal", "wheat", "rice", "poha", "milk"]
user_choice = "-"
cart = []

while user_choice != "0":
    if user_choice in "1234567":
        print("Adding {} to cart.".format(user_choice))

    else:
        print("Please select option from the below list.")
        for number, item in enumerate(available_items):
            print("{}:\t{}".format(number + 1, item))
    user_choice = input()
else:
    print("Your shopping cart:\n{}".format(cart))

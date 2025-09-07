def calculate_total(cart_items):
    if not cart_items:
        return "Cart is empty"

    total = sum(cart_items.values())
    if len(cart_items) > 5:
        total *= 0.9  
    return total


if __name__ == "__main__":
    cart_items = {}
    n = int(input("Enter number of items in cart: "))
    i=0
    for i in range(n):
        item = input("Enter item name: ")
        price = float(input(f"Enter price of {item}: "))
        cart_items[item] = price

    result = calculate_total(cart_items)
    print(f"Total Price: {result}")

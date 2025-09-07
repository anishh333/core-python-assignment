def add_item(menu, item):
    if item not in menu:
        menu.append(item)
    return menu

def remove_item(menu, item):
    if item in menu:
        menu.remove(item)
    else:
        print(f"{item} not found in menu")
    return menu

def check_item(menu, item):
    if item in menu:
        return f"{item} is available"
    else:
        return f"{item} is not available"


if __name__ == "__main__":
    menu = input("Enter initial menu items (comma separated): ").split(",")

    add_item_name = input("Enter item to add: ")
    menu = add_item(menu, add_item_name.strip())

    remove_item_name = input("Enter item to remove: ")
    menu = remove_item(menu, remove_item_name.strip())

    check_item_name = input("Enter item to check availability: ")
    availability = check_item(menu, check_item_name.strip())

    print(f"Updated menu: {menu}")
    print(f"Availability: {availability}")

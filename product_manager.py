inventory = {
    'tablet': 25,
    'laptop': 40,
    'pc': 50,
    'TV': 20,
    'phone': 10
}


def show_inventory():
    if not inventory:
        print('sorry stockroom is empty⚠️')
    else:
        print('\n list of product: ')
    for name, qty in inventory.items():
        print(f'{name} : {qty}')
    print('-'*30)


def add_product():
    name = input('what is the name of new product? ')
    if name in inventory:
        print(f'product {name} already exists (quantity: {inventory[name]})')
    try:
        qty = int(input('quntity: '))
        if qty < 0:
            raise ValueError
    except ValueError:
        print('quantity should be a positive number.❌')
        return
    inventory[name] = qty
    print(f'product {name} added with quantity {qty}✅')


def update_quantity():
    name = input('which product de you want to update? ')
    if name not in inventory:
        print(f'product {name} does not exist in inventory.‼️')
        return
    try:
        qty = int(
            input(f"new quantity for '{name}' (current: {inventory[name]}): "))
        if qty < 0:
            raise ValueError
    except ValueError:
        print('quantity should be a positive number.❌')
        return
    inventory[name] = qty
    print(f"quantity of '{name}' updated to {qty}.✅")


def delete_product():
    name = input('product name to delete: ')
    if name in inventory:
        del inventory[name]
        print(f"product '{name}' deleted.🗑️")
    else:
        print(f"product '{name}' not found.❌")


def check_product():
    name = input("product name to search: ")
    if name in inventory:
        print(f"Yes, '{name}' is available. (Quantity: {inventory[name]})")
    else:
        print(f"No, '{name}' does not exist in inventory.")


def main():

    actions = {
        "1": show_inventory,
        "2": add_product,
        "3": update_quantity,
        "4": delete_product,
        "5": check_product,
    }
    while True:
        for key, func in actions.items():
            print(f"{key} -> {func.__name__}")
        choice = input("Your choice: ")
        if choice == "0":
            print("Goodbye!👋 ")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid option.❌ ")


if __name__ == "__main__":
    main()

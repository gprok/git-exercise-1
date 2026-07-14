def display_menu():
    print("1. Products")
    print("2. Add Product")
    print("3. Delete Product")
    print("4. Modify Product")
    print("5. Set Product Category")
    print("0. Exit")

def get_menu_option():
    option = input("Choose: ")
    try:
        option = int(option)
        return option
    except:
        return -1


def show_products():
    if len(products) == 0:
        print("No products yet.")
        return
    print("Product Catalog")
    for i in range(len(products)):
        p = products[i]
        print(str(i + 1) + ". " + p["name"] + " - $" + str(p["price"]) + " (" + p["category"] + ")")


def add_product():
    print("Adding a product")
    name = input("Name: ")
    price = input("Price: ")
    try:
        price = float(price)
    except:
        print("Invalid price, setting to 0")
        price = 0
    products.append({"name": name, "price": price, "category": "Uncategorized"})
    print("Product added!")


def delete_product():
    print("Deleting a product")
    show_products()
    if len(products) == 0:
        return
    index = input("Enter the number of the product to delete: ")
    try:
        index = int(index) - 1
        if index < 0 or index >= len(products):
            print("Invalid product number")
            return
        removed = products.pop(index)
        print(removed["name"] + " was deleted.")
    except:
        print("Invalid input")


def modify_product():
    print("Modifying a product")
    show_products()
    if len(products) == 0:
        return
    index = input("Enter the number of the product to modify: ")
    try:
        index = int(index) - 1
        if index < 0 or index >= len(products):
            print("Invalid product number")
            return
    except:
        print("Invalid input")
        return

    print("Leave blank to keep the current value.")
    new_name = input("New name (" + products[index]["name"] + "): ")
    new_price = input("New price (" + str(products[index]["price"]) + "): ")

    if new_name != "":
        products[index]["name"] = new_name
    if new_price != "":
        try:
            products[index]["price"] = float(new_price)
        except:
            print("Invalid price, keeping the old one")

    print("Product updated!")


def set_product_category():
    print("Setting product category")
    show_products()
    if len(products) == 0:
        return
    index = input("Enter the number of the product: ")
    try:
        index = int(index) - 1
        if index < 0 or index >= len(products):
            print("Invalid product number")
            return
    except:
        print("Invalid input")
        return

    category = input("Enter category: ")
    products[index]["category"] = category
    print("Category updated!")


products = []
option = -1

while option != 0:
    display_menu()
    option = get_menu_option()
    if option == 1:
        show_products()
    elif option == 2:
        add_product()
    elif option == 3:
        delete_product()
    elif option == 4:
        modify_product()
    elif option == 5:
        set_product_category()
    elif option == -1:
        print("Please give a number")
    elif option == 0:
        print("Bye!")
    else:
        print("Invalid option")

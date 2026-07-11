
def display_menu():
    print("1. Products")
    print("2. Add Product")
    print("3. Delete Product")
    print("4. Set product's category")
    print("0. Exit")

def get_menu_option():
    option = input("Choose: ")
    try:
        option = int(option) 
        return option
    except:
        return -1


option = -1

while option != 0:
    display_menu()
    option = get_menu_option()
    if option == 1:
        print("Product Catalog")
    elif option == 2:
        print("Adding a product")
    elif option == 3:
        print("Deleting a product")
    elif option==4:
        print("Set product's category)
    elif option == -1:
        print("Please give a number")
    elif option == 0:
        print("Bye!")
    else:
        print("Invalid option")


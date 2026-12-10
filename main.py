from storage.json_storage import JSONStorage 
from models.menu_item import menuItems
from data_structures.menu_array import MenuArray


storage = JSONStorage()

menu = MenuArray()


def load_menu():

    menu_data = storage.load_data("menu")

    for item_data in menu_data["items"]:

        item = menuItems.from_dict(item_data)

        menu.append(item)


def save_menu():

    items = []

    for i in range(menu.size):

        item = menu.get(i)

        items.append(item.to_dict())

    storage.save_data("menu", {
        "items": items
    })


load_menu()


def display_menu():

    menu_data = storage.load_data("menu")

    print("\n========== CAFE MENU ==========")

    if len(menu_data["items"]) == 0:

        print("No menu items available.")

    else:

        for item_data in menu_data["items"]:
            item = menuItems.from_dict(item_data)

            item.display()

    print("=" * 45)





def add_menu_item():

    print("\n========== ADD MENU ITEM ==========")

    name = input("Enter item name: ")
    category = input("Enter category: ")

    try:

        price = float(input("Enter price: "))

        if price <= 0:
            print("Price must be greater than zero.")
            return

    except ValueError:

        print("Invalid price!")
        return

    item_id = 101

    for i in range(menu.size):

        if menu.get(i).id >= item_id:

            item_id = menu.get(i).id + 1

    item = menuItems(
        item_id,
        name,
        category,
        price
    )

    menu.append(item)

    save_menu()

    print("\nMenu item added successfully!")


def search_menu_item():

    name = input("\nEnter item name to search: ").lower()

    found = False

    for i in range(menu.size):

        item = menu.get(i)

        if item.name.lower() == name:

            item.display()

            found = True

    if not found:

        print("Item not found.")


def delete_menu_item():

    try:

        item_id = int(input("\nEnter item ID to delete: "))

    except ValueError:

        print("Invalid ID!")
        return

    for i in range(menu.size):

        item = menu.get(i)

        if item.id == item_id:

            menu.delete(i)

            save_menu()

            print("Item deleted successfully!")

            return

    print("Item not found.")




def admin_dashboard():

    while True:

        print("\n========== ADMIN DASHBOARD ==========")

        print("1. View Menu")
        print("2. Add Menu Item")
        print("3. Search Menu Item")
        print("4. Delete Menu Item")
        print("0. Back")

        choice = input("\nEnter choice: ")

        if choice == "1":

            display_menu()

        elif choice == "2":

            add_menu_item()

        elif choice == "3":

            search_menu_item()

        elif choice == "4":

            delete_menu_item()

        elif choice == "0":

            break

        else:

            print("Invalid choice!")


def staff_dashboard():

    while True:

        print("\n========== STAFF DASHBOARD ==========")
        print("1. View Menu")
        print("0. Back")

        choice = input("Enter choice: ")

        if choice == "1":

            display_menu()

        elif choice == "0":

            break

        else:

            print("Invalid choice!")


def customer_dashboard():

    while True:

        print("\n========== CUSTOMER DASHBOARD ==========")
        print("1. View Menu")
        print("0. Back")

        choice = input("Enter choice: ")

        if choice == "1":

            display_menu()

        elif choice == "0":

            break

        else:

            print("Invalid choice!")


def main():

    while True:

        print("\n====================================")
        print("       CAFE MANAGEMENT SYSTEM")
        print("====================================")

        print("1. Admin")
        print("2. Staff")
        print("3. Customer")
        print("0. Exit")

        choice = input("\nSelect your role: ")

        if choice == "1":

            admin_dashboard()

        elif choice == "2":

            staff_dashboard()

        elif choice == "3":

            customer_dashboard()

        elif choice == "0":

            print("\nThank you for using Cafe Management System!")
            break

        else:

            print("\nInvalid choice! Try again.")


if __name__ == "__main__":

    main()

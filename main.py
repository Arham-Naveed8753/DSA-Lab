from storage.json_storage import JSONStorage 
from models.menu_item import menuItems



storage = JSONStorage()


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


def admin_dashboard():
    

    while True:

        print("\n========== ADMIN DASHBOARD ==========")
        print("1. View Menu")
        print("0. Back")

        choice = input("Enter choice: ")

        if choice == "1":

            display_menu()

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

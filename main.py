from storage.json_storage import JSONStorage 
from models.menu_item import menuItems
from data_structures.menu_array import MenuArray
from models.order import Order
from data_structures.order_linklist import OrderLinkedList


storage = JSONStorage()

menu = MenuArray()

# Menu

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

# Creating Orders 


# Initialize order linked list
orders = OrderLinkedList()


def load_orders():

    order_data = storage.load_data("orders")

    for order_info in order_data["orders"]:

        order = Order.from_dict(order_info)

        orders.append(order)


def save_orders():

    all_orders = []

    current = orders.head

    while current is not None:

        all_orders.append(current.data.to_dict())

        current = current.next

    storage.save_data("orders", {
        "orders": all_orders
    })


load_orders()

# How customer will select menu items and place order

def get_next_order_id():

    order_id = 1001

    current = orders.head

    while current is not None:

        if current.data.id >= order_id:

            order_id = current.data.id + 1

        current = current.next

    return order_id


def place_order():

    print("\n========== PLACE ORDER ==========")

    customer_name = input("Enter your name: ").strip()

    if not customer_name:

        print("Customer name cannot be empty.")
        return

    cart = []
    total = 0

    while True:

        display_menu()

        try:

            item_id = int(input("\nEnter item ID: "))
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:

                print("Quantity must be greater than zero.")
                continue

        except ValueError:

            print("Please enter valid numbers.")
            continue

        selected_item = None

        for i in range(menu.size):

            item = menu.get(i)

            if item.id == item_id and item.available:

                selected_item = item
                break

        if selected_item is None:

            print("Item not found or unavailable.")
            continue

        item_total = selected_item.price * quantity

        cart.append({
            "id": selected_item.id,
            "name": selected_item.name,
            "price": selected_item.price,
            "quantity": quantity
        })

        total += item_total

        print(f"Added {selected_item.name} to your order.")

        another = input("\nAdd another item? (y/n): ").lower()

        if another != "y":

            break

    if len(cart) == 0:

        print("Your order is empty.")
        return

    order = Order(
        order_id=get_next_order_id(),
        customer_name=customer_name,
        items=cart,
        total=total
    )

    orders.append(order)

    save_orders()

    print("\n========== ORDER PLACED ==========")

    order.display()

    print("\nYour order has been saved successfully!")


# Customer Order history their previous orders


def view_customer_orders():

    name = input("\nEnter your name: ").strip().lower()

    current = orders.head
    found = False

    while current is not None:

        order = current.data

        if order.customer_name.lower() == name:

            order.display()
            found = True

        current = current.next

    if not found:

        print("No orders found for this name.")



# Order Management for staff

def update_order_status():

    try:

        order_id = int(input("\nEnter Order ID: "))

    except ValueError:

        print("Invalid Order ID!")
        return

    order = orders.search(order_id)

    if order is None:

        print("Order not found.")
        return

    print("\nCurrent Status:", order.status)

    print("\n1. Pending")
    print("2. Preparing")
    print("3. Ready")
    print("4. Completed")
    print("5. Cancelled")

    choice = input("\nSelect new status: ")

    statuses = {
        "1": "Pending",
        "2": "Preparing",
        "3": "Ready",
        "4": "Completed",
        "5": "Cancelled"
    }

    if choice not in statuses:

        print("Invalid status!")
        return

    order.status = statuses[choice]

    save_orders()

    print("Order status updated successfully!")


def staff_view_orders():

    print("\n========== ALL CUSTOMER ORDERS ==========")

    orders.display()



# Dashboards


def staff_dashboard():

    while True:

        print("\n========== STAFF DASHBOARD ==========")

        print("1. View Menu")
        print("2. View All Orders")
        print("3. Update Order Status")
        print("0. Back")

        choice = input("\nEnter choice: ")

        if choice == "1":

            display_menu()

        elif choice == "2":

            staff_view_orders()

        elif choice == "3":

            update_order_status()

        elif choice == "0":

            break

        else:

            print("Invalid choice!")



def customer_dashboard():

    while True:

        print("\n========== CUSTOMER DASHBOARD ==========")

        print("1. View Menu")
        print("2. Place Order")
        print("3. View My Orders")
        print("0. Back")

        choice = input("\nEnter choice: ")

        if choice == "1":

            display_menu()

        elif choice == "2":

            place_order()

        elif choice == "3":

            view_customer_orders()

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

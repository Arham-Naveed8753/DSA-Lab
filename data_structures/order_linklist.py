
class OrderNode:

    def __init__(self, order):

        self.data = order
        self.next = None


class OrderLinkedList:

    def __init__(self):

        self.head = None
        self.tail = None
        self.size = 0


    # Insert a new order at the end
    def append(self, order):

        new_node = OrderNode(order)

        if self.head is None:

            self.head = new_node
            self.tail = new_node

        else:

            self.tail.next = new_node
            self.tail = new_node

        self.size += 1


    # Search order using its ID
    def search(self, order_id):

        current = self.head

        while current is not None:

            if current.data.id == order_id:

                return current.data

            current = current.next

        return None


    # Display all orders
    def display(self):

        if self.head is None:

            print("\nNo orders found.")
            return

        current = self.head

        while current is not None:

            current.data.display()

            current = current.next


    # Convert linked list into a Python list
    def get_all(self):

        orders = []

        current = self.head

        while current is not None:

            orders.append(current.data)

            current = current.next

        return orders


    # Delete an order by ID
    def delete(self, order_id):

        current = self.head
        previous = None

        while current is not None:

            if current.data.id == order_id:

                if previous is None:

                    self.head = current.next

                else:

                    previous.next = current.next

                if current == self.tail:

                    self.tail = previous

                self.size -= 1

                return True

            previous = current
            current = current.next

        return False

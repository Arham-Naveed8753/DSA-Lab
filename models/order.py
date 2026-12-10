
from datetime import datetime


class Order:

    def __init__(
        self,
        order_id,
        customer_name,
        items,
        total,
        status="Pending",
        order_type="normal",
        table_number=None,
        created_at=None
    ):

        self.id = order_id
        self.customer_name = customer_name
        self.items = items
        self.total = float(total)
        self.status = status
        self.order_type = order_type
        self.table_number = table_number

        self.created_at = created_at or datetime.now().isoformat()


    def to_dict(self):

        return {
            "id": self.id,
            "customer_name": self.customer_name,
            "items": self.items,
            "total": self.total,
            "status": self.status,
            "order_type": self.order_type,
            "table_number": self.table_number,
            "created_at": self.created_at
        }


    @classmethod
    def from_dict(cls, data):

        return cls(
            order_id=data["id"],
            customer_name=data["customer_name"],
            items=data["items"],
            total=data["total"],
            status=data["status"],
            order_type=data.get("order_type", "normal"),
            table_number=data.get("table_number"),
            created_at=data.get("created_at")
        )


    def display(self):

        print("\n" + "-" * 45)
        print(f"Order ID: {self.id}")
        print(f"Customer: {self.customer_name}")
        print(f"Status: {self.status}")
        print(f"Order Type: {self.order_type}")

        for item in self.items:

            print(
                f"{item['name']} x {item['quantity']} "
                f"@ Rs. {item['price']:.2f}"
            )

        print(f"Total: Rs. {self.total:.2f}")
        print(f"Created At: {self.created_at}")
        print("-" * 45)

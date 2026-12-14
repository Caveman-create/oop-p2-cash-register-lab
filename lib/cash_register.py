#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if not isinstance(value, int) or not 0 <= value <= 100:
            print("Not valid discount")
        else:
            self._discount = value

    def add_item(self, item, price, quantity=1):
        self.total += price * quantity
        # Add item once per quantity, so multiples show up in items
        for _ in range(quantity):
            self.items.append(item)
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity
        })

    def apply_discount(self):
        if self.discount == 0:
            print("There is no discount to apply.")
        else:
            self.total = self.total * (1 - self.discount / 100)
            # Print $800 not $800.0 to match test exactly
            total_str = int(self.total) if self.total == int(self.total) else self.total
            print(f"After the discount, the total comes to ${total_str}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            return
        last = self.previous_transactions.pop()
        self.total -= last["price"] * last["quantity"]
        # Remove that many items from the end of items list
        for _ in range(last["quantity"]):
            if self.items:
                self.items.pop()
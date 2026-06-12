#!/usr/bin/env python3

class CashRegister:
    """
    A cash register system for managing items, calculating totals, applying discounts,
    and managing transactions.
    """

    def __init__(self, discount=0):
        """
        Initialize the cash register with optional discount.
        
        Args:
            discount (int): Percentage discount (0-100). Defaults to 0 if not provided.
        """
        self._discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        """
        Get the current discount percentage.
        
        Returns:
            int: The discount percentage (0-100)
        """
        return self._discount

    @discount.setter
    def discount(self, value):
        """
        Set the discount percentage with validation.
        
        Ensures discount is an integer between 0-100 inclusive.
        Prints error message if validation fails.
        
        Args:
            value (int): The discount percentage to set
        """
        if not isinstance(value, int) or value < 0 or value > 100:
            print("Not valid discount")
        else:
            self._discount = value

    def add_item(self, item, price, quantity=1):
        """
        Add an item to the cash register.
        
        Updates:
        - Increases the total by (price * quantity)
        - Adds item(s) to the items list (repeated by quantity)
        - Records transaction in previous_transactions
        
        Args:
            item (str): The name of the item being added
            price (float): The price of a single unit of the item
            quantity (int): The number of units being added. Defaults to 1.
        """
        # Add to total
        self.total += price * quantity
        
        # Add item(s) to items list, repeated by quantity
        for _ in range(quantity):
            self.items.append(item)
        
        # Record transaction with item, price, and quantity
        transaction = {
            "item": item,
            "price": price,
            "quantity": quantity
        }
        self.previous_transactions.append(transaction)

    def apply_discount(self):
        """
        Apply the discount percentage to the total.
        
        Calculates the discounted total and prints a success message.
        
        Prints error message if no transactions exist or if discount is 0.
        """
        # Check if there are any transactions
        if not self.previous_transactions:
            print("There is no discount to apply.")
            return
        
        # Check if discount is set
        if self.discount == 0:
            print("There is no discount to apply.")
            return
        
        # Calculate and apply discount to the total
        discounted_total = self.total * (1 - self.discount / 100)
        self.total = discounted_total
        
        # Print success message with updated total
        print(f"After the discount, the total comes to ${int(self.total)}.")

    def void_last_transaction(self):
        """
        Remove the last transaction from the register.
        
        Updates:
        - Removes the last transaction from previous_transactions
        - Subtracts the transaction's cost from the total
        - Removes the item(s) from the items list
        
        Prints error message if no transactions exist.
        """
        # Check if there are any transactions to void
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return
        
        # Remove the last transaction
        last_transaction = self.previous_transactions.pop()
        
        # Subtract the transaction's total cost from the register total
        self.total -= last_transaction["price"] * last_transaction["quantity"]
        
        # Remove the item(s) from the items list
        for _ in range(last_transaction["quantity"]):
            self.items.pop()

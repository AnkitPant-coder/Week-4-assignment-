#==============================================================================
# Small Shop Billing and Inventory System
# A small grocery shop in Kathmandu wants to automate its billing counter.
# When a customer places an order, the program should calculate the total bill
# and update the remaining stock. If a customer asks for more than what is in
# stock, the program should skip that item and notify the shopkeeper.
# Made by: Ankit Pant
#==============================================================================

# Initialize inventory with some items and their prices
inventory = {
    "Rice": {"price": 120, "stock": 20},
    "Milk": {"price": 90, "stock": 10},
    "Bread": {"price": 60, "stock": 15},
    "Eggs": {"price": 15, "stock": 30}
}

# Customer's shopping cart
cart = {
    "Rice": 2,
    "Milk": 3,
    "Eggs": 12
}

# Function to process customer order
def process_order(inventory, cart):

    # Initialize total bill
    total_bill = 0

    # Display the bill
    print("------- BILL -------")

    # Loop through each item in the cart
    for item, quantity in cart.items():

        # Check stock availability
        if item in inventory and inventory[item]["stock"] >= quantity:

            # Calculate cost
            cost = inventory[item]["price"] * quantity
            total_bill += cost

            # Update stock
            inventory[item]["stock"] -= quantity

            # Print itemized bill
            print(f"{item}: {quantity} x {inventory[item]['price']} = {cost}")

        else:
            print(f"Item '{item}' is not available in sufficient quantity.")

    # Print total bill
    print(f"\nTotal Bill: Rs. {total_bill}")
    print("------- THANK YOU FOR SHOPPING WITH US! -------")

    # Print updated inventory
    print("\nUpdated Inventory:")
    for item, details in inventory.items():
        print(f"{item}: {details['stock']} units available")


# Process the customer's order
process_order(inventory, cart)
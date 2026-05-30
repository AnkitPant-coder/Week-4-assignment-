#=========================================================================================
#Build a simple ATM function for a local cooperative bank in Lalitpur. The 
#function should handle three actions: check balance, deposit, and withdraw. 
#Each account has a PIN for security. The function should refuse the action if 
#the PIN is wrong. 
#=========================================================================================

# Account data with PINs and balances

accounts = {
    "A001": {"name": "Ramesh Thapa", "balance": 15000, "pin": "1234"},
    "A002": {"name": "Sunita KC", "balance": 8500, "pin": "5678"},
    "A003": {"name": "Bikash Rai", "balance": 22000, "pin": "9012"}
}

# Function to handle ATM actions

def atm(account_id, pin, action, amount=0):

    # Check if account exists

    if account_id not in accounts:
        return "Error: Account not found."
    
    account = accounts[account_id]

    # Validate PIN

    if pin != account["pin"]:
        return "Error: Incorrect PIN. Access denied."

    action = action.lower()
        
    # Check Balance action 

    if action == "check balance":
        return f"Account: {account['name']} - Balance: Rs. {account['balance']}"
    
    # Deposit action
    
    elif action == "deposit":
        if amount <= 0:
            return "Error: Deposit amount must be positive."
        account["balance"] += amount
        return f"Deposit successful. New balance: Rs. {account['balance']}"
    
    # Withdraw action

    elif action == "withdraw":
        if amount <= 0:
            return "Error: Withdrawal amount must be positive."
        if amount > account["balance"]:
            return "Error: Insufficient funds."
        account["balance"] -= amount
        return f"Withdrawal successful. New balance: Rs. {account['balance']}"
    
    else:
        return "Error: Invalid action. Please choose 'check balance', 'deposit', or 'withdraw'."

# Example usage of the ATM function

print(atm("A001", "1234", "check balance"))
print(atm("A002", "0000", "withdraw", 2000))
print(atm("A002", "5678", "deposit", 3000))
print(atm("A003", "9012", "withdraw", 25000))
print(atm("A004", "1111", "check balance"))

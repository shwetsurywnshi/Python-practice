# a) ATM Security: Create a decorator that checks whether a user has entered the correct PIN before performing a transaction.  b) Create a generator to generate unique student IDs sequentially.
# Decorator to check PIN
def check_pin(func):
    def wrapper():
        pin = input("Enter your ATM PIN: ")

        if pin == "1234":
            print("PIN verified successfully!")
            func()
        else:
            print("Incorrect PIN! Transaction denied.")

    return wrapper


# Transaction function
@check_pin
def transaction():
    print("Transaction successful!")
    print("Please collect your cash.")


# Function call
transaction()
import os
from cryptography.fernet import Fernet

# --- SECURITY SETUP ---
security_key = Fernet.generate_key()  
cipher_suite = Fernet(security_key)

#variable setup
ORDER_COUNT = 0
MAIN_EXIT = False
PASSWORD = 1234
#clear screen function
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def load_orders():
    """Reads encrypted orders from the text file and returns a list of orders."""
    orders = []
    current_order = []

    try:
        with open("order_data.txt", "r", encoding="utf8") as f:
            for line in f:
                line = line.strip()
                if line == "":
                    if current_order:
                        orders.append(current_order)
                        current_order = []
                else:
                    current_order.append(line)
        if current_order:
            orders.append(current_order)
    except FileNotFoundError:
        return []

    return orders

def decrypt_order(order_lines):
    """Decrypts all lines belonging to a single order."""
    decrypted = []
    for encrypted in order_lines:
        decrypted.append(cipher_suite.decrypt(encrypted.encode("utf8")).decode("utf8"))
    return decrypted

def authentication():
    clear_screen
    global PASSWORD
    password = int(input("Enter password: "))
    if password == PASSWORD:
        pass
    else:
        print("Access denied")
        authentication()

def admin_screen():
    clear_screen()
    authentication()
    print("Admin — View All Orders\n")

    orders = load_orders()

    if not orders:
        print("No orders found.")
        input("\nPress Enter to return...")
        return

    # Display all orders
    for i, order in enumerate(orders):
        decrypted = decrypt_order(order)
        print(f"Order {i+1}:")
        for line in decrypted:
            print("  " + line)
        print()

    input("Press Enter to return...")

def store_data(order_number, order_product, price):
    encrypted_number = cipher_suite.encrypt(f"Order number {order_number}".encode("utf-8"))
    encrypted_product = cipher_suite.encrypt(order_product.encode("utf-8"))
    encrypted_price = cipher_suite.encrypt(price.encode("utf-8"))

    with open("order_data.txt", "a", encoding="utf8") as f:
        f.write(encrypted_number.decode() + "\n")
        f.write("  " + encrypted_product.decode() + "\n")
        f.write("  " + encrypted_price.decode() + "\n\n")

def clear_data():
    open("order_data.txt", "w", encoding="utf8").close()

clear_data()
# --- ORDER SCREEN ---
def order_screen():
    global ORDER_COUNT
    exit_flag = False
    while exit_flag == False:
        clear_screen()
        order_number = 100000 + ORDER_COUNT

        print("Menu:")
        print("\n (1) Cheeseburger $10")
        print(" (2) Chicken Burger $12")
        print(" (3) BBQ Burger $14")

        order = int(input("\n Input item number to order: "))

        if order == 1:
            order_product = "Cheeseburger"
            price = "$10"
        elif order == 2:
            order_product = "Chicken Burger"
            price = "$12"
        elif order == 3:
            order_product = "BBQ Burger"
            price = "$14"
        else:
            print("Invalid option")
            input("Press Enter...")
            continue

        print(f"\n Your order is a {order_product}. That will be {price}")
        order_again = input("Order again? (y/n)")
        if order_again == "n":
            exit_flag = True

        store_data(order_number, order_product, price)
        ORDER_COUNT += 1

# --- MAIN MENU ---
def main():
    global MAIN_EXIT
    clear_screen()
    print("Food order system")
    print("\n   (1) Order food")
    print("\n   (2) Ticket screen")
    print("\n   (3) Admin")
    print("\n   (4) Exit")

    choice = int(input("\nCommand: "))

    if choice == 1:
        order_screen()
        
    elif choice == 2:
        pass

    elif choice == 3:
        admin_screen()

    elif choice == 4:
        MAIN_EXIT = True

# --- MAIN LOOP ---
while MAIN_EXIT == False:
    main()


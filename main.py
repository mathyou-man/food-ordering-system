import os
from cryptography.fernet import Fernet

# --- SECURITY SETUP ---
security_key = Fernet.generate_key()   # <-- FIXED: now actually generates a key
cipher_suite = Fernet(security_key)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def store_data(order_number, order_product, price):
    # Encrypt each field
    encrypted_number = cipher_suite.encrypt(f"Order number {order_number}".encode("utf-8"))
    encrypted_product = cipher_suite.encrypt(order_product.encode("utf-8"))
    encrypted_price = cipher_suite.encrypt(price.encode("utf-8"))

    with open("order_data.txt", "a", encoding="utf8") as f:
        f.write(encrypted_number.decode() + "\n")
        f.write("  " + encrypted_product.decode() + "\n")
        f.write("  " + encrypted_price.decode() + "\n\n")

def clear_data():
    open("order_data.txt", "w", encoding="utf8").close()

# --- MAIN PROGRAM ---
order_count = 0
clear_data()

while True:
    clear_screen()
    order_number = 100000 + order_count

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
    input("Press Enter to order again...")

    store_data(order_number, order_product, price)
    order_count += 1

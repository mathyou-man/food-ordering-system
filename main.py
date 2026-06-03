import os

def clear_screen():
    '''Clears the screen'''
    os.system('cls' if os.name == 'nt' else 'clear')

def store_data():
    with open("order_data.txt", "a", encoding="utf8") as f:
        f.write(f"Order number {order_number}\n")
        f.write(f"  {order_product}\n")
        f.write(f"  {price}\n\n")
    
def clear_data():
    with open("order_data.txt", "w", encoding="utf8"):
        pass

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
    
    print("\n Your order is a " + order_product + ". That will be " + price)
    print("Press enter to order again.")
    input()
    clear_screen()
    order_count += 1
    store_data()

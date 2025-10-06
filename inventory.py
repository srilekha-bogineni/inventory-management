import json

# ---- Data structure ----
inventory = {}

# ---- Functions ----
def add_product():
    pid = input("Enter Product ID: ")
    name = input("Enter Product Name: ")
    qty = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))
    inventory[pid] = {"name": name, "qty": qty, "price": price}
    print(f"{name} added successfully!")

def update_product():
    pid = input("Enter Product ID to update: ")
    if pid in inventory:
        qty = int(input("Enter new Quantity: "))
        price = float(input("Enter new Price: "))
        inventory[pid]["qty"] = qty
        inventory[pid]["price"] = price
        print("Product updated successfully!")
    else:
        print("Product not found!")

def delete_product():
    pid = input("Enter Product ID to delete: ")
    if pid in inventory:
        del inventory[pid]
        print("Product deleted!")
    else:
        print("Product not found!")

def view_inventory():
    print("\n--- Inventory ---")
    for pid, details in inventory.items():
        print(f"ID: {pid}, Name: {details['name']}, Qty: {details['qty']}, Price: ₹{details['price']}")
    print("-----------------\n")

def save_data():
    with open("inventory.json", "w") as f:
        json.dump(inventory, f)
    print("Data saved!")

def load_data():
    global inventory
    try:
        with open("inventory.json", "r") as f:
            inventory = json.load(f)
        print("Data loaded successfully!")
    except FileNotFoundError:
        print("No previous data found.")

# ---- Main menu ----
def main():
    load_data()
    while True:
        print("\n1. Add Product\n2. Update Product\n3. Delete Product\n4. View Inventory\n5. Save & Exit")
        ch = input("Enter choice: ")
        if ch == "1":
            add_product()
        elif ch == "2":
            update_product()
        elif ch == "3":
            delete_product()
        elif ch == "4":
            view_inventory()
        elif ch == "5":
            save_data()
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
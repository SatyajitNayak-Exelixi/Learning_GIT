menu = {
    1: {"name": "Masala Dosa", "price": 80},
    2: {"name": "Veg Biryani", "price": 150},
    3: {"name": "Filter Coffee", "price": 40},
    4: {"name": "Paneer Tikka", "price": 220}
}

order = []
total = 0

print("--- Welcome to the Cafe ---")
for item_id, details in menu.items():
    print(f"{item_id}. {details['name']} - ₹{details['price']}")

while True:
    choice = input("\nEnter item number (or 'done' to finish): ").strip().lower()
    
    if choice == 'done':
        break
    
    if choice.isdigit() and int(choice) in menu:
        item = menu[int(choice)]
        order.append(item)
        total += item["price"]
        print(f"Added {item['name']} to your order.")
    else:
        print("Invalid selection. Please try again.")

print("\n--- Order Summary ---")
for item in order:
    print(f"- {item['name']}: ₹{item['price']}")
print(f"Total Amount: ₹{total}")

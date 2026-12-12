class Order:
    def __init__(self, order_id, item_name, size, price):
        self.order_id = order_id
        self.item_name = item_name
        self.size = size
        self.price = price
        self.status = "Pending"


def get_int_input(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Whoa there—please enter a valid number, not random keyboard poetry.")


def main():
    menu = {
        1: ("Campus Drip Coffee", 2.75),
        2: ("Iced Oat Latte", 4.50),
        3: ("Caramel Macchiato", 4.75),
        4: ("Matcha Cloud", 5.00),
    }
    size_multipliers = {"S": 1.0, "M": 1.25, "L": 1.5}
    orders = []
    next_order_id = 101
    admin_pin = "1234"

    while True:
        print("\n=== CAMPUS COFFEE SHOP (NO SHARPIES ALLOWED) ===")
        print("1. Customer: Place Order")
        print("2. Barista: View & Complete Queue")
        print("3. Manager: Edit Menu & View Summary")
        print("4. Exit")

        choice = get_int_input("Select an option: ")

        if choice == 1:
            if not menu:
                print("The menu is currently empty! Someone took 'minimalist' too far.")
                continue

            print("\n--- Menu ---")
            for key, (name, base_price) in sorted(menu.items()):
                print(f"{key}. {name} (Base: ${base_price:.2f})")

            item_choice = get_int_input("Pick a drink number: ")
            if item_choice not in menu:
                print("That drink number isn't on the menu. Try again.")
                continue

            size = input("Choose size (S / M / L): ").strip().upper()
            if size not in size_multipliers:
                print("Invalid size—defaulting to M so you still get caffeinated.")
                size = "M"

            name, base_price = menu[item_choice]
            final_price = round(base_price * size_multipliers[size], 2)
            order = Order(next_order_id, name, size, final_price)
            orders.append(order)
            print(f"Order #{order.order_id} placed: [{order.size}] {order.item_name} (${order.price:.2f}) -> Pending")
            next_order_id += 1

        elif choice == 2:
            pending = [o for o in orders if o.status == "Pending"]
            print("\n--- Pending Barista Queue (FIFO) ---")
            if not pending:
                print("Queue is spotless! Go wipe down a counter or stretch.")
                continue

            for o in pending:
                print(f"Order #{o.order_id} | [{o.size}] {o.item_name} | Status: {o.status}")

            done_id = get_int_input("Enter Order # to mark Done (or 0 to go back): ")
            if done_id == 0:
                continue

            matched = next((o for o in pending if o.order_id == done_id), None)
            if matched:
                matched.status = "Done"
                print(f"Order #{matched.order_id} marked as Done! Ring that bell.")
            else:
                print("Order ID not found in active queue.")

        elif choice == 3:
            pin = input("Enter Manager PIN: ").strip()
            if pin != admin_pin:
                print("Access denied. Nice try, sneaky student.")
                continue

            print("\n--- Manager Console ---")
            print("1. Add Menu Item")
            print("2. Remove Menu Item")
            print("3. View Completed Order Summary")
            mgr_choice = get_int_input("Choose action: ")

            if mgr_choice == 1:
                new_name = input("New drink name: ").strip()
                try:
                    new_price = float(input("Base price (e.g., 4.25): ").strip())
                except ValueError:
                    print("Invalid price. Drink rejected.")
                    continue
                if new_name and new_price > 0:
                    next_key = max(menu.keys(), default=0) + 1
                    menu[next_key] = (new_name, new_price)
                    print(f"Added '{new_name}' (${new_price:.2f}) to the menu.")
                else:
                    print("Drink needs a real name and a positive price.")

            elif mgr_choice == 2:
                for key, (name, price) in sorted(menu.items()):
                    print(f"{key}. {name} (${price:.2f})")
                rem_key = get_int_input("Enter menu number to remove: ")
                if rem_key in menu:
                    removed = menu.pop(rem_key)
                    print(f"Removed '{removed[0]}' from the menu.")
                else:
                    print("Menu item not found.")

            elif mgr_choice == 3:
                completed = [o for o in orders if o.status == "Done"]
                total_revenue = sum(o.price for o in completed)
                print(f"Completed drinks: {len(completed)} | Total sales: ${total_revenue:.2f}")

        elif choice == 4:
            print("Shutting down system. May your code compile on the first try!")
            break
        else:
            print("Invalid selection, please try again.")


if __name__ == "__main__":
    main()

# -------------------------------
# Simple Shopping Cart Application
# -------------------------------

# ID -> (item_name, price, stock)
inventory = {
    1: ("Rice (5kg)", 320.0, 20),
    2: ("Atta (5kg)", 285.0, 18),
    3: ("Sugar (1kg)", 45.0, 60),
    4: ("Tea (250g)", 110.0, 30),
    5: ("Milk (1L)", 55.0, 40),
}

def show_menu(inv: dict) -> None:
    print("\n--- Store Menu ---")
    print(f"{'ID':<4}{'Item':<20}{'Price(Rs)':>12}{'Stock':>8}")
    print("-" * 46)
    for item_id, (name, price, stock) in inv.items():
        print(f"{item_id:<4}{name:<20}{price:>12.2f}{stock:>8}")

def ask_item_and_qty(inv: dict):
    """
    Prompt for one item + quantity with validation.
    Returns (item_id, qty) or None if the user enters 0 to finish.
    """
    while True:
        try:
            item_id = int(input("\nEnter Item ID (0 to checkout): ").strip())
        except ValueError:
            print("Please enter a numeric Item ID.")
            continue

        if item_id == 0:
            return None

        if item_id not in inv:
            print("Invalid Item ID.")
            continue

        name, price, stock = inv[item_id]
        if stock <= 0:
            print(f"Sorry, '{name}' is out of stock.")
            continue

        try:
            qty = int(input("Enter quantity: ").strip())
        except ValueError:
            print("Quantity must be a whole number.")
            continue

        if qty <= 0:
            print("Quantity must be greater than zero.")
            continue
        if qty > stock:
            print(f"Only {stock} available, please choose a smaller quantity.")
            continue

        return item_id, qty

def collect_customer_details():
    print("\n--- Customer Details ---")
    customer_name = input("Enter your name: ").strip()
    phone = input("Enter your phone number: ").strip()
    address = input("Enter your address: ").strip()

    while True:
        try:
            distance_km = float(input("Enter distance from store (km): ").strip())
            if distance_km < 0:
                print("Distance cannot be negative.")
                continue
            break
        except ValueError:
            print("Please enter a valid number for distance.")
    return customer_name, phone, address, distance_km

def delivery_charge(distance_km: float):
    # <=15km → 50; <=30km → 100; else no delivery
    if distance_km <= 15:
        return 50.0
    if distance_km <= 30:
        return 100.0
    return None  # no delivery

def print_final_bill(cart: dict, customer_name: str, phone: str, address: str,
                     distance_km: float, charge):
    print("\n=========== FINAL BILL ==========")
    print(f"Customer : {customer_name}")
    print(f"Phone    : {phone}")
    print(f"Address  : {address}")
    print(f"Distance : {distance_km:.2f} km")
    print("----------------------------------")
    print(f"{'Item':<20}{'Qty':>6}{'Price':>10}{'Line Total':>14}")
    print("-" * 49)

    subtotal = 0.0
    for item_id, entry in cart.items():
        name = entry["name"]
        price = entry["price"]
        qty = entry["qty"]
        line_total = price * qty
        subtotal += line_total
        print(f"{name:<20}{qty:>6}{price:>10.2f}{line_total:>14.2f}")

    print("-" * 49)
    print(f"{'Subtotal':>36}: {subtotal:>10.2f} Rs")
    if charge is None:
        print(f"{'Delivery':>36}: {'N/A':>10}")
        total = subtotal
        print("\nNo delivery available beyond 30 km.")
    else:
        print(f"{'Delivery':>36}: {charge:>10.2f} Rs")
        total = subtotal + charge

    print(f"{'TOTAL':>36}: {total:>10.2f} Rs")
    print("==================================\n")
    return subtotal, total

def main():
    cart = {}  # item_id -> {"name": str, "price": float, "qty": int}

    print("\nWelcome to the Store!")
    while True:
        show_menu(inventory)
        choice = ask_item_and_qty(inventory)
        if choice is None:
            break

        item_id, qty = choice
        name, price, stock = inventory[item_id]

        # add/update cart
        if item_id in cart:
            cart[item_id]["qty"] += qty
        else:
            cart[item_id] = {"name": name, "price": price, "qty": qty}

        # update stock
        inventory[item_id] = (name, price, stock - qty)

        print(f"Added {qty} × '{name}' to your cart.")

        # optional: ask if they want to continue
        again = input("Add more items? (y/n): ").strip().lower()
        if again == "n":
            break

    if not cart:
        print("\nYour cart is empty. Goodbye!")
        return

    # customer details and delivery
    customer_name, phone, address, distance_km = collect_customer_details()
    charge = delivery_charge(distance_km)

    # final bill
    print_final_bill(cart, customer_name, phone, address, distance_km, charge)

if __name__ == "__main__":
    main()

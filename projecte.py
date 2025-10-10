#Create a shopping cart with the following basic functionalities:
#Display a menu of items with the corresponding quantities available in the store and the cost of the items.
# Accept customer input for the items required.
#Display a message if the item is out of stock.
#Take input of customer details.
#Calculate delivery charges based on the distance from the store.
#Display a final bill with the items purchased and the customer details.
#------------------------------------
#Display a menu of items with the corresponding quantities
#available in the store and the cost of the items.

# ID -> (item_name, price, stock) dict(key, value pairs)

inventory = {
    1: ("Rice (5kg)", 320.0, 20),
    2: ("Atta (5kg)", 285.0, 18),
    3: ("Sugar (1kg)", 45.0, 60),
    4: ("Tea (250g)", 110.0, 30),
    5: ("Milk (1L)", 55.0, 40),
}
cart = {}
def show_menu(inv):
    print("\n--- Store Menu ---")
    print(f"{'ID':<4}{'Item_name':<20}{'Price(Rs)':>12}{'Stock':>8}")
    print("-"*46)

    for item_id, (item_name, price, stock) in inv.items():
        print(f"{item_id:<4}{item_name:<20}{price:>12.2f}{stock:>8}")

if __name__ == "__main__":
    show_menu(inventory)

# Accept customer input for the items required.
#customer type item - let them type quantity.
#that checks in menu- if in stock available - not in stock(no)
# ask for item id

# --- step: accept customer input for item + quantity and validate ---
item_id = int(input("Enter Item ID: "))

# check the item id exists
if item_id not in inventory:
    print("Invalid Item ID.")
else:
    item_name, price, stock = inventory[item_id]
    # ask for quantity only after we know the item exists
    qty = int(input("Enter quantity: "))

    # out-of-stock check
    if stock <= 0:
        print(f"Sorry, '{item_name}' is out of stock.")
    # quantity validations
    elif qty <= 0:
        print("Quantity must be greater than zero.")
    elif qty > stock:
        print(f"Only {stock} available, please choose a smaller quantity.")
    else:
        cart[item_id] = (qty, price, stock)
        print(f"Add {qty} × '{item_name}' to your cart.")



#Take input of customer details.

# ask for customer's name
customer_name = input("Enter your name: ")
# ask for phone number
phone = input("Enter your phone number: ")
# ask for address
address = input("Enter your address: ")
distance_km = float(input("Enter distance from store (in km): "))

# show summary
print("\n Customer details recorded successfully!\n")
print(f"Name    : {customer_name}")
print(f"Phone   : {phone}")
print(f"Address : {address}")
print(f"Distance: {distance_km}")

#Calculate delivery charges based on the distance from the store.
#For delivery charges- If upto 15 km then 50 Rs- If 15 to 30  km then 100 rs- Else- No delivery available

if distance_km <= 15:
    charge = 50
elif distance_km <= 30:
    charge = 100
else:
    charge = None

if charge is None:
    print("No delivery available beyond 30 km.")
else:
    print(f"Delivery charge is {charge} Rs.")

#Display a final bill with the items purchased and the customer details.
def print_final_bill(cart,item_name,phone,address,distance_km,charge):
    print("\n=========== FINAL BILL ==========")
    print(f"Customer : {customer_name}")
    print(f"Phone    : {phone}")
    print(f"Address  : {address}")
    print(f"Distance : {distance_km:.2f} km")
    print("----------------------------------")

    #header
    print(f"{'Item':<20}{'Qty':>6}{'Price':>10}{'Line Total':>14}")
    print("-" * 49)

    #goes through each added cart items
    subtotal = 0.0
    for item_id, (qty, price, item_name) in cart.items():
        line_total = qty * price #totoal price of product line
        subtotal += line_total # subtotal running
        print(f"{item_name:<20}{qty:>6}{price:>10.2f}{line_total:>14.2f}")

    print("-" * 50)
    print(f"{'Subtotal':>36}: {subtotal:>10.2f} Rs")

    if charge is None:
        print(f"{'Delivery':>36}: {'N/A':>10}")
        total = subtotal
        print("\n No delivery available beyond 30 km.")
    else:
        print(f"{'Delivery':>36}: {charge:>10.2f} Rs")
        total = subtotal + charge

    print(f"{'TOTAL':>36}: {total:>10.2f} Rs")
    print("==================================\n")
    return subtotal, total

# call the bill printer
subtotal, total = print_final_bill(cart, customer_name, phone, address, distance_km, charge)
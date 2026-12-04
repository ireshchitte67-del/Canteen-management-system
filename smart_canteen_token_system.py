# ============================================
# Smart Canteen Token System - Single File
# MIT Academy of Engineering - PSC Mini Project
# Team: Iresh Chitte, Ritesh Birajdar, Kedar Ghopne, Abu Zidan
# SP1 Menu - Ritesh | SP2 Token - Kedar | SP3 Billing - Iresh | SP4 Receipt - Abu Zidan
# ============================================

# ---------- SP1: MENU ----------
TODAY_MENU = {
    1: {"name": "Vada Pav", "price": 20, "available": True},
    2: {"name": "Samosa", "price": 15, "available": True},
    3: {"name": "Tea", "price": 10, "available": True},
    4: {"name": "Coffee", "price": 15, "available": False},
    5: {"name": "Maggi", "price": 30, "available": True}
}

def show_menu():
    print("\\n====== TODAY'S MENU ======")
    for item_id, item in TODAY_MENU.items():
        if item["available"]:
            print(f"{item_id}. {item['name']} - Rs {item['price']}")
    print("0. Finish Order")
    print("==========================")

# ---------- SP2: ORDER + TOKEN ----------
token_counter = 100
kitchen_queue = []

def generate_token():
    global token_counter
    token_counter += 1
    kitchen_queue.append(token_counter)
    return token_counter

def take_order():
    cart = []
    while True:
        try:
            item_id = int(input("Enter Item ID (0 to Finish): "))
            if item_id == 0:
                break
            if item_id not in TODAY_MENU:
                print("Invalid ID! Try again.")
                continue
            if not TODAY_MENU[item_id]["available"]:
                print("Item not available today!")
                continue
            qty = int(input(f"Qty for {TODAY_MENU[item_id]['name']}: "))
            cart.append({"id": item_id, "name": TODAY_MENU[item_id]["name"], "price": TODAY_MENU[item_id]["price"], "qty": qty})
            print(f"Added {TODAY_MENU[item_id]['name']} x{qty}")
        except ValueError:
            print("Enter valid number")
    return cart

# ---------- SP3: BILLING + GST + UPI ----------
def calculate_bill(cart):
    total = sum(item["price"] * item["qty"] for item in cart)
    gst = total * 0.05
    final = total + gst
    return total, gst, final

def generate_upi_link(final, token):
    return f"upi://pay?pa=canteen@upi&pn=MIT Canteen&am={final:.2f}&tn=Token{token}"

# ---------- SP4: RECEIPT + KITCHEN NOTIFICATION ----------
def generate_receipt(token, cart, total, gst, final, upi_link):
    receipt_text = f"\\n====== BILL RECEIPT ======\\nTOKEN NO: {token}\\n--------------------------\\n"
    for item in cart:
        receipt_text += f"{item['name']} x{item['qty']} = Rs {item['price']*item['qty']}\\n"
    receipt_text += f"--------------------------\\nTotal: Rs {total}\\nGST (5%): Rs {gst:.2f}\\nFinal: Rs {final:.2f}\\n--------------------------\\nUPI Link: {upi_link}\\nStatus: Paid - Notification sent to Kitchen\\nBill saved on Phone\\n==========================\\n"
    filename = f"receipt_{token}.txt"
    with open(filename, "w") as f:
        f.write(receipt_text)
    print(receipt_text)
    print(f"Bill saved as {filename}")
    print(f"\\n[Kitchen Notification] New Order Token {token} received at /kitchen")
    return receipt_text

# ---------- MAIN INTEGRATION ----------
def main():
    print("Welcome to Smart Canteen Token System")
    print("Student Scanned QR at Table\\n")
    show_menu()
    cart = take_order()
    if not cart:
        print("No items ordered. Exit.")
        return
    token = generate_token()
    print(f"\\nToken Generated: {token}")
    print(f"Current Queue: {kitchen_queue}")
    total, gst, final = calculate_bill(cart)
    print(f"\\nTotal {total} -> GST {gst:.2f} -> Final {final:.2f}")
    upi_link = generate_upi_link(final, token)
    print("UPI Link Generated")
    generate_receipt(token, cart, total, gst, final, upi_link)
    print("\\n[Kitchen] If Kitchen marks READY -> Update Status to READY")

if __name__ == "__main__":
    main()

# Smart Canteen Token System for Single-Counter Rush Management
MIT Academy of Engineering | PSC Mini Project

## Problem
1 billing counter, 40-50 students, long queue. Manual billing 2-3 min per student. Paper bills lost.

## Solution
QR Scan -> See TODAY Menu -> Order from Phone -> Token Number -> UPI Pay -> Digital Bill -> Kitchen Notify at /kitchen. Time reduced 3 min to 30 sec.

## Explanation

**SP1 - Menu:** `TODAY_MENU` dictionary with name, price, available. `show_menu()` shows only available items. If item finished, set False.

**SP2 - Order + Token:** `take_order()` takes Item ID + Qty and makes cart list. `generate_token()` gives token 101, 102... and adds to `kitchen_queue`. First Come First Serve.

**SP3 - Billing:** `calculate_bill()` = sum(price * qty). GST = total * 0.05. Final = total + GST. `generate_upi_link()` makes `upi://pay?pa=canteen@upi` link for GPay/PhonePe.

**SP4 - Receipt:** `generate_receipt()` makes bill and saves as `receipt_101.txt`. Digital bill, no paper. Prints Kitchen Notification for /kitchen.

**Main (app.py):** Connects all: `show_menu() -> take_order() -> generate_token() -> calculate_bill() -> generate_receipt()`

## Run
python main.py

## Demo Output
TOKEN NO: 101
Vada Pav x2 = Rs 40
GST (5%): Rs 2.00
Final: Rs 42.00
Status: Paid - Notification sent to Kitchen

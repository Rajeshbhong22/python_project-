print("=" * 50)
print(" " * 15, "welcome to restaurant", " " * 12)
print("=" * 50)

print("""

    1: {"tea": 10},
    2: {"coffee": 20},
    3: {"sandwich": 50},
    4: {"burger": 100},
    5: {"pasta": 150},
    6: {"salad": 100},
    7: {"soup": 80},
    8: {"french fries": 50},
    9: {"milkshake": 60},
    10: {"ice cream": 60},

""")

bill = 0
amount = []
qty = []
item = []

menu = {
    1: {"tea": 10},
    2: {"coffee": 20},
    3: {"sandwich": 50},
    4: {"burger": 100},
    5: {"pasta": 150},
    6: {"salad": 100},
    7: {"soup": 80},
    8: {"french fries": 50},
    9: {"milkshake": 60},
    10: {"ice cream": 60},
}

while True:
    choice = int(input("Enter your choice (0 to exit): "))
    if choice == 0:
        print("Exit")
        break
    if choice in menu:
        item.append(list(menu[choice].keys()))
        quantity = int(input("Enter the quantity: "))
        qty.append(quantity)

        if choice == 1:
            item_amount = quantity * 10
        elif choice == 2:
            item_amount = quantity * 20
        elif choice == 3:
            item_amount = quantity * 50
        elif choice == 4:
            item_amount = quantity * 100
        elif choice == 5:
            item_amount = quantity * 150
        elif choice == 6:
            item_amount = quantity * 100
        elif choice == 7:
            item_amount = quantity * 80
        elif choice == 8:
            item_amount = quantity * 50
        elif choice == 9:
            item_amount = quantity * 60
        elif choice == 10:
            item_amount = quantity * 60

        amount.append(item_amount)
        bill += item_amount
    else:
        print("Invalid choice")

print("\n" + "=" * 50)
print(" " * 18 + "RESTAURANT BILL")
print("=" * 50)

print(f"{'Sr.No':<8}{'Item':<20}{'Qty':<8}{'Amount'}")
print("-" * 50)

for i in range(len(item)):
    print(f"{i+1:<8}{item[i][0]:<20}{qty[i]:<8}{amount[i]}")

print("-" * 50)
print(f"{'Total Bill':<36}{bill}")
print("=" * 50)
print("       Thank You! Visit Again")
print("=" * 50)
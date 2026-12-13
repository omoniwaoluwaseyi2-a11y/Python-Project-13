# Snack Vending Machine

# PART 1: A function that works out change and sends it back with it back with return
def calculate_change(paid, price):
    change = paid - price  
    return change

snack_price = 25
print("===== SNACK VENDING MACHINE =====")
print(f"This snack costs {snack_price} units.")
print("Accepted coins: 1, 5, 10, 25\n")

total_inserted = 0
coins_inserted = 0

# PART 3: Keep accepting coins until enough money is unserted
while True:
    coin = int(input("Insert a coin until enough money is inserted"))

    # PART 4: Reject any coin that ismn't a valid value
    if coin != 1 and coin != 5 and coin != 10 and coin != 25:
        print("invalid coin, try again!\n")
        continue

    # PART 5: Add the valid coin to the running total
    total_inserted += coin
    coins_inserted += 1
    print(f"Inserted {coin}. Total so far: {total_inserted}\n")

    if total_inserted >= snack_price:
        print("Enough money inserted!\n")
        break
change_due = calculate_change(total_inserted, snack_price)

print("Dispensing your snack...")

if change_due == 0:
    pass
else:
    print(f"Here is your change: {change_due} units")

# PART 9: Print a short summary of the purchase
print("\n===== PURCHASE SUMMARY =====")
print("Snack Price:", snack_price)
print("Coins Inserted:",total_inserted)
print("Total Paid:", total_inserted)
print("Change  Given:", change_due)
print("===============================")
print("Thanks for your purchase!")
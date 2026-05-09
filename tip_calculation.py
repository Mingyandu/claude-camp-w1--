def calculate_tip(bill, tip_percent):
    tip_amount = bill * (tip_percent / 100)
    return round(tip_amount, 2)
def calculate_total(bill, tip_amount):
    total = bill + tip_amount
    return round(total, 2)
print("=== Tip Calculator ===")

bill = float(input("Enter the bill amount ($): "))
tip_amount = calculate_tip(bill, tip_percent)
total = calculate_total(bill, tip_amount)

print(f"\nBill amount:  ${bill}")
print(f"Tip ({tip_percent}%):    ${tip_amount}")
print(f"Total amount: ${total}")
A = str(input("Product Name: "))
B = float(input("Unit Price: "))
C = int(input("Quantity: "))
Discount = 0.1
Tax = 0.07
Total = round(B * C, 2)
print("Total (before tax and discount):", Total)
if C >= 5:
    DiscountAmount = round(B * C * Discount, 2)
    print("Discount Amount:", DiscountAmount)
    Total_after_Discount = round(B * C - DiscountAmount, 2)
    print("Total (after discount):", Total_after_Discount)
    Total_Before_Tax = round((B * C) - DiscountAmount, 2)
    tax_amount = round(Total_Before_Tax * Tax, 2)
    print("Tax Amount:", tax_amount)
    FinalTotal = round(Total_Before_Tax + tax_amount, 2)
    print("Final Total (after tax):", FinalTotal)
else:
    Total_Before_Tax = round(B * C, 2)
    tax_amount = round(Total_Before_Tax * Tax, 2)
    print("Tax Amount:", tax_amount)
    FinalTotal = round(Total_Before_Tax + tax_amount, 2)
    print("Final Total (after tax):", FinalTotal)

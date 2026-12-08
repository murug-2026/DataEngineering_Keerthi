A = str(input("Product Name: "))
B = float(input("Unit Price: "))
C = int(input("Quantity: "))
Discount = 0.1
Tax = 0.07
Total = round(B * C, 2)
print("Total (before tax and discount):", Total)
if C >= 5:
    DisA = round(B * C * Discount, 2)
    print("Discount Amount:", DisA)
    TAD = round(B * C - DisA, 2)
    print("Total (after discount):", TAD)
    TBT = round((B * C) - DisA, 2)
    T = round(TBT * Tax, 2)
    print("Tax Amount:", T)
    FT = round(TBT + T, 2)
    print("Final Total (after tax):", FT)
else:
    TBT = round(B * C, 2)
    T = round(TBT * Tax, 2)
    print("Tax Amount:", T)
    FT = round(TBT + T, 2)
    print("Final Total (after tax):", FT)

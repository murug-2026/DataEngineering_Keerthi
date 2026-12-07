A = str(input("Enter a product name: "))
B = int(input("Enter products unit price: "))
C = int(input("Enter products quantity: "))
Tax = 0.07
print("Product Name: " + A)
Total = B * C
print("Total (before tax):", Total)
TaxAmount = Total * Tax
print("Tax Amount:", TaxAmount)
FinalTotal = Total + TaxAmount
print("Final Total (after tax):", FinalTotal)

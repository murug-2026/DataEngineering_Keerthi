Choice = str(input("Do you want to add a product? (yes/no): "))
total_bill = 0.0
while Choice.lower() == "yes":
    product_name = input("Enter the product name: ")
    product_price = float(input("Enter the product price: "))
    product_quantity = int(input("Enter the product quantity: "))

    amount = product_price * product_quantity
    total_bill = total_bill + amount
    print("\nProduct Added Successfully!")
    print(f"Product: {product_name}")
    print(f"Quantity: {product_quantity}")
    print(f"Price: ₹{product_price}")
    print(f"Amount: ₹{amount}")

    print(f"\nCurrent Bill: ₹{total_bill}")
    
    print(f"Product '{product_name}' added successfully!")
    
    Choice = str(input("Do you want to add another product? (yes/no): "))
    if Choice.lower() != "yes":
        print(f"\nFinal Bill: ₹{total_bill}")
        print("Thank you for adding products!")
        break

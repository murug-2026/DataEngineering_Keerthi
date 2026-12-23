import pandas as pd
file_path =r"D:\Projects\DataEngineering_Keerthi\Python_Practice\Grocery_Products.xlsx"
df = pd.read_excel(file_path)

#Main Menu
print("=" * 45)
print("        GROCERY SHOP BILLING SYSTEM")
print("=" * 45)

#Options
print("\n1. Display All Products")
print("2. Search Product")
print("3. Check Product Stock")
print("4. Exit")

choice = input("\nEnter your choice: ")

if choice == "1":
    print("\nAVAILABLE PRODUCTS")
    print(df.to_string(index=False))

elif choice == "2":

    product_name = input("\nEnter product name: ")
    result = df[
        df["Product_Name"].str.contains(
            product_name,
            case=False,
            na = False
        )
    ]

    if not result.empty:
        print("\nPRODUCT FOUND")
        print(result.to_string(index=False))
    else:
        print("\nProduct not found!")

elif choice == "3":
    product_id = input("\nEnter Product ID: ")
    result = df[df["Product_ID"] == product_id]

    if not result.empty:
        print("\nPRODUCT FOUND")
        print(result.to_string(index=False))
    else:
        print("\nProduct not found!")
else:
    print("\nExiting the program. Thank you for using the Grocery Shop Billing System!")
# Adding to the cart
# Adding products to the cart

Product_Choice = input(
    "\nDo you want to add products to the cart? (yes/no): "
).lower()

if Product_Choice == "yes":

    cart = []
    Bill = 0

    while True:

        product_name = input(
            "\nEnter product name (or type 'done' to finish): "
        )

        if product_name.lower() == "done":
            break

        result = df[
            df["Product_Name"].str.contains(
                product_name,
                case=False,
                na=False
            )
        ]

        if result.empty:
            print("Product not found!")
            continue

        # Get product details
        product = result.iloc[0]

        product_id = product["Product_ID"]
        actual_name = product["Product_Name"]
        price = product["Price"]
        stock = product["Stock"]

        print("\nProduct Found!")
        print("Product Name:", actual_name)
        print("Price:", price)
        print("Available Stock:", stock)

        Quantity = int(input("Enter the quantity required: "))

        if Quantity <= 0:
            print("Please enter a valid quantity!")
            continue

        if Quantity > stock:
            print("Insufficient stock!")
            continue

        total_amount = price * Quantity

        # Store product in cart
        cart.append({
            "Product_ID": product_id,
            "Product_Name": actual_name,
            "Price": price,
            "Quantity": Quantity,
            "Total": total_amount
        })

        Bill += total_amount

        print("\nProduct added to cart successfully!")
        print("Current Bill Amount:", Bill)

    # Display final cart
    if cart:

        cart_df = pd.DataFrame(cart)

        print("\n" + "=" * 65)
        print("                 GROCERY SHOP BILL")
        print("=" * 65)

        print(cart_df.to_string(index=False))
        Total_Products = len(cart)
        Total_Quantity = sum(item["Quantity"] for item in cart)
        print("\n Total Products:", Total_Products)
        print("\n Total Quantity:", Total_Quantity)
        print("-" * 65)
        print(f"Total Bill Amount: Rs. {Bill:.2f}")
        print("=" * 65)

        print("\nThank you for shopping with us!")

    else:
        print("\nYour cart is empty!")

elif Product_Choice == "no":
    print("\nThank you for visiting!")

else:
    print("\nInvalid choice!")




import pandas as pd

# Import Excel Dataset
file_path =r"D:\Projects\DataEngineering_Keerthi\Python_Practice\Grocery_Products.xlsx"
df = pd.read_excel(file_path)

# Main Menu
print("=" * 45)
print("        GROCERY SHOP BILLING SYSTEM")
print("=" * 45)

print("\n1. Display All Products")
print("2. Search Product")
print("3. Check Product Stock")
print("4. Exit")

choice = input("\nEnter your choice: ")

# Option 1: Display All Products
if choice == "1":

    print("\nAVAILABLE PRODUCTS")
    print(df.to_string(index=False))


# Option 2: Search Product
elif choice == "2":

    product_name = input("\nEnter product name: ")

    result = df[
        df["Product_Name"].str.contains(
            product_name,
            case=False,
            na=False
        )
    ]

    if not result.empty:

        print("\nPRODUCT FOUND")
        print(result.to_string(index=False))

    else:

        print("\nProduct not found!")


# Option 3: Check Product Stock
elif choice == "3":

    product_id = input("\nEnter Product ID: ")

    result = df[df["Product_ID"] == product_id]

    if not result.empty:

        print("\nPRODUCT STOCK DETAILS")

        print(
            result[
                ["Product_ID", "Product_Name", "Stock"]
            ].to_string(index=False)
        )

    else:

        print("\nInvalid Product ID!")


# Option 4: Exit
elif choice == "4":

    print("\nThank you for visiting!")


# Invalid Choice
else:

    print("\nInvalid choice!")
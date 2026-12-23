import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_excel(r"D:\Projects\DataEngineering_Keerthi\Python_Practice\Grocery_Products.xlsx")
print(df.head(8))
Product_Name = df["Product_Name"]
print(Product_Name)
Stock = df.loc[df["Stock"] > 50,["Product_Name", "Stock"]]
print(Stock)

Stock.plot(kind = "line", x = "Product_Name", y = "Stock", title = "Products with Stock greater than 50")
plt.xlabel("Product Name")
plt.ylabel("Stock")
plt.show()
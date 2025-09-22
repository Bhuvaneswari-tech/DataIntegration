import pandas as pd

# Sales in three branches
branch1 = pd.DataFrame({"Product": ["Laptop", "Mouse"], "Sales": [20, 100]})
branch2 = pd.DataFrame({"Product": ["Laptop", "Keyboard"], "Sales": [30, 50]})
branch3 = pd.DataFrame({"Product": ["Mouse", "Keyboard"], "Sales": [150, 70]})

# Combine
all_sales = pd.concat([branch1, branch2, branch3])

# Group by Product
total_sales = all_sales.groupby("Product")["Sales"].sum().reset_index()
print("Total Sales Across Branches:\n", total_sales)

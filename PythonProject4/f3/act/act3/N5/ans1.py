# Create an inventory dictionary containing product names and their quantities:
inventory = {
    "Laptop": 5,
    "Mouse": 15,
    "Keyboard": 8,
    "Monitor": 3,
    "Headset": 12,
    "Printer": 2
}
# Using loops and conditional statements:
# 1. Display all products with their quantities.
# 2. Display products with fewer than 5 stocks.
# 3. Display products with 10 or more stocks.
# 4. Count how many products are out of stock (quantity equals 0).
# 5. Calculate the total number of items in the inventory.
# 6. Identify the product with the highest quantity.

ans= []
for i, j in inventory.items():
    if j > 0:
        ans.append(j)
ans1 = sum(ans)
# print(ans1)
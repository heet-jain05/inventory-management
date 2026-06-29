from products import create_product

products = [
    ("Pen", "Stationery", 100, 10.50),
    ("Pencil", "Stationery", 200, 5.00),
    ("Notebook", "Stationery", 50, 40.00),
    ("Mouse", "Electronics", 20, 500.00),
    ("Keyboard", "Electronics", 15, 800.00),
    ("Monitor", "Electronics", 5, 12000.00),
    ("Milk", "Grocery", 30, 28.00),
    ("Bread", "Grocery", 25, 35.00),
    ("Rice", "Grocery", 40, 60.00),
    ("Sugar", "Grocery", 18, 45.00),
]

for product in products:
    create_product(*product)

print("Products seeded successfully.")
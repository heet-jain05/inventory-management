from products import *
from db import create_table

create_table()


def print_products(products):
    if not products:
        print("\nNo products found.")
        return

    print("\n" + "-" * 110)

    print(
        f"{'ID':<5}"
        f"{'NAME':<20}"
        f"{'CATEGORY':<15}"
        f"{'QTY':<10}"
        f"{'PRICE':<10}"
        f"{'CREATED AT':<30}"
    )

    print("-" * 110)

    for p in products:
        print(
            f"{p['id']:<5}"
            f"{p['name']:<20}"
            f"{p['category']:<15}"
            f"{p['qty']:<10}"
            f"{p['price']:<10}"
            f"{str(p['created_at']):<30}"
        )

    print("-" * 110)


print("\n========== VIEW ALL PRODUCTS ==========")

try:
    all_products = get_all_products()
    print_products(all_products)

except Exception as e:
    print("Error fetching products:", e)


print("\n========== CREATE PRODUCT ==========")

try:
    product_id = create_product("Biscuits", "food", 25, 10.00)

    print("\n" + "-" * 50)

    print(f"Product ID      : {product_id}")
    print("Product created successfully.")

    print("-" * 50)

except Exception as e:
    print("Error creating product:", e)


print("\n========== GET PRODUCT BY ID ==========")

try:
    product = get_product(product_id)

    if product:
        print("\n" + "-" * 50)

        print(f"ID          : {product['id']}")
        print(f"Name        : {product['name']}")
        print(f"Category    : {product['category']}")
        print(f"Quantity    : {product['qty']}")
        print(f"Price       : ₹{product['price']}")
        print(f"Created At  : {product['created_at']}")

        print("-" * 50)

    else:
        print("Product not found.")

except Exception as e:
    print("Error fetching product:", e)


print("\n========== UPDATE QUANTITY ==========")

try:
    old_product = get_product(product_id)

    updated = update_qty(product_id, 40)

    if updated:
        updated_product = get_product(product_id)

        print("\n" + "-" * 50)

        print(f"Product ID      : {updated_product['id']}")
        print(f"Product Name    : {updated_product['name']}")
        print(f"Old Quantity    : {old_product['qty']}")
        print(f"New Quantity    : {updated_product['qty']}")

        print("-" * 50)

    else:
        print("Product not found.")

except Exception as e:
    print("Error updating quantity:", e)

print("\n========== UPDATE PRICE ==========")

try:
    old_product = get_product(product_id)

    updated = update_price(product_id, 20.00)

    if updated:
        updated_product = get_product(product_id)

        print("\n" + "-" * 50)

        print(f"Product ID      : {updated_product['id']}")
        print(f"Product Name    : {updated_product['name']}")
        print(f"Old Price       : ₹{old_product['price']}")
        print(f"New Price       : ₹{updated_product['price']}")

        print("-" * 50)

    else:
        print("Product not found.")

except Exception as e:
    print("Error updating price:", e)


print("\n========== VIEW UPDATED PRODUCT ==========")

try:
    updated_product = get_product(product_id)

    if updated_product:
        print("\n" + "-" * 50)

        print(f"ID          : {updated_product['id']}")
        print(f"Name        : {updated_product['name']}")
        print(f"Category    : {updated_product['category']}")
        print(f"Quantity    : {updated_product['qty']}")
        print(f"Price       : ₹{updated_product['price']}")
        print(f"Created At  : {updated_product['created_at']}")

        print("-" * 50)

except Exception as e:
    print("Error viewing updated product:", e)


print("\n========== SEARCH PRODUCT BY NAME ==========")

try:
    search_results = search_by_name("pen")
    print_products(search_results)

except Exception as e:
    print("Error searching products:", e)


print("\n========== LOW STOCK PRODUCTS ==========")

try:
    low_stock_products = get_low_stock(15)
    print_products(low_stock_products)

except Exception as e:
    print("Error fetching low stock products:", e)

print("\n========== CATEGORY SUMMARY ==========")

try:
    summary = get_category_summary()

    print("\n" + "-" * 55)

    print(f"{'CATEGORY':<20}" f"{'TOTAL QTY':<15}" f"{'AVG PRICE':<15}")

    print("-" * 55)

    for item in summary:
        print(
            f"{item['category']:<20}"
            f"{item['total_qty']:<15}"
            f"{item['avg_price']:<15}"
        )

    print("-" * 55)

except Exception as e:
    print("Error fetching category summary:", e)


print("\n========== DELETE PRODUCT ==========")

try:
    deleted = delete_product(product_id)

    if deleted:
        print("\n" + "-" * 50)

        print(f"Deleted Product ID : {product_id}")
        print("Product deleted successfully.")

        print("-" * 50)

    else:
        print("Product not found.")

except Exception as e:
    print("Error deleting product:", e)


print("\n========== FINAL PRODUCTS LIST ==========")

try:
    final_products = get_all_products()
    print_products(final_products)

except Exception as e:
    print("Error fetching final products:", e)

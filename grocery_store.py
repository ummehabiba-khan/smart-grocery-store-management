"""Smart Grocery Store Management System
Author: Muzammal Ali
A beginner-friendly, menu-driven, in-memory grocery inventory and sales app.
"""

LOW_STOCK_LIMIT = 5
CURRENCY = "Rs."
MENU_OPTIONS = {
    "1": "Add New Product",
    "2": "View All Products",
    "3": "Search Product",
    "4": "Update Product Stock",
    "5": "Process Customer Sale",
    "6": "View Sales Records",
    "7": "Generate Store Report",
    "8": "Exit",
}

def create_sample_products():
    """Return the four products required by the assessment brief."""
    return [
        {"id": 101, "name": "Milk", "category": "Dairy", "price": 250.0, "stock": 20},
        {"id": 102, "name": "Bread", "category": "Bakery", "price": 120.0, "stock": 15},
        {"id": 103, "name": "Rice", "category": "Grains", "price": 300.0, "stock": 30},
        {"id": 104, "name": "Eggs", "category": "Dairy", "price": 30.0, "stock": 50},
    ]

def read_integer(prompt, minimum=None):
    """Read an integer and keep asking until it meets the minimum."""
    while True:
        try:
            value = int(input(prompt).strip())
            if minimum is not None and value < minimum:
                print(f"Error: Enter a whole number greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Error: Please enter a valid whole number.")

def read_positive_price(prompt):
    """Read a price that must be greater than zero."""
    while True:
        try:
            value = float(input(prompt).strip())
            if value <= 0:
                print("Error: Price must be greater than zero.")
                continue
            return value
        except ValueError:
            print("Error: Please enter a valid numeric price.")

def find_product(products, search_value):
    """Find a product by ID or by a full/partial product name."""
    search_text = str(search_value).strip()
    if not search_text:
        return []
    if search_text.isdigit():
        product_id = int(search_text)
        return [product for product in products if product["id"] == product_id]
    search_text = search_text.casefold()
    return [product for product in products if search_text in product["name"].casefold()]

def display_products(products):
    """Display products in a readable table."""
    if not products:
        print("No products found.")
        return
    print("\n{:<8} {:<18} {:<15} {:>12} {:>8}".format(
        "ID", "Name", "Category", "Price (Rs.)", "Stock"))
    print("-" * 66)
    for product in products:
        print("{:<8} {:<18} {:<15} {:>12.2f} {:>8}".format(
            product["id"], product["name"], product["category"],
            product["price"], product["stock"]))

def add_product(products):
    """Collect details, reject duplicate IDs, and append a product."""
    print("\n--- Add New Product ---")
    while True:
        product_id = read_integer("Enter product ID: ", minimum=1)
        if any(product["id"] == product_id for product in products):
            print("Error: This product ID already exists.")
        else:
            break
    while True:
        name = input("Enter product name: ").strip()
        if name:
            break
        print("Error: Product name cannot be empty.")
    while True:
        category = input("Enter product category: ").strip()
        if category:
            break
        print("Error: Product category cannot be empty.")
    price = read_positive_price("Enter unit price: ")
    stock = read_integer("Enter opening stock: ", minimum=0)
    products.append({
        "id": product_id, "name": name.title(), "category": category.title(),
        "price": price, "stock": stock,
    })
    print(f"Success: {name.title()} was added.")

def search_product_menu(products):
    """Search by numeric product ID or all/part of a product name."""
    term = input("\nEnter product ID or name: ").strip()
    matches = find_product(products, term)
    display_products(matches)

def update_product_stock(products):
    """Add units to stock or replace the current stock quantity."""
    print("\n--- Update Product Stock ---")
    product_id = read_integer("Enter product ID: ", minimum=1)
    matches = find_product(products, str(product_id))
    if not matches:
        print("Error: Product not found.")
        return
    product = matches[0]
    print("1. Add units")
    print("2. Set new stock quantity")
    choice = input("Choose an option: ").strip()
    if choice == "1":
        quantity = read_integer("Enter units to add: ", minimum=1)
        product["stock"] += quantity
    elif choice == "2":
        quantity = read_integer("Enter new stock quantity: ", minimum=0)
        product["stock"] = quantity
    else:
        print("Error: Invalid stock update option.")
        return
    print(f"Success: {product['name']} stock is now {product['stock']}.")

def process_sale(products, sales_records):
    """Complete a sale only when the product and requested stock are valid."""
    print("\n--- Process Customer Sale ---")
    product_id = read_integer("Enter product ID to purchase: ", minimum=1)
    matches = find_product(products, str(product_id))
    if not matches:
        print("Error: Product not found. Sale cancelled.")
        return
    product = matches[0]
    quantity = read_integer("Enter purchase quantity: ", minimum=1)
    if quantity > product["stock"]:
        print(f"Error: Insufficient stock. Available quantity: {product['stock']}. Sale cancelled.")
        return
    total = product["price"] * quantity
    product["stock"] -= quantity
    sale = {
        "product_id": product["id"], "product_name": product["name"],
        "quantity": quantity, "unit_price": product["price"], "total": total,
    }
    sales_records.append(sale)
    print("\n--- Purchase Summary ---")
    print(f"Product        : {product['name']}")
    print(f"Product ID     : {product['id']}")
    print(f"Quantity       : {quantity}")
    print(f"Unit price     : {CURRENCY} {product['price']:.2f}")
    print(f"Total amount   : {CURRENCY} {total:.2f}")
    print(f"Remaining stock: {product['stock']}")

def view_sales_records(sales_records):
    """Display every completed sale and the total revenue."""
    if not sales_records:
        print("No completed sales yet.")
        return
    print("\n{:<18} {:>8} {:>12} {:>14}".format(
        "Product", "Quantity", "Unit Price", "Total (Rs.)"))
    print("-" * 56)
    for sale in sales_records:
        print("{:<18} {:>8} {:>12.2f} {:>14.2f}".format(
            sale["product_name"], sale["quantity"],
            sale["unit_price"], sale["total"]))
    print(f"Total revenue: {CURRENCY} {sum(sale['total'] for sale in sales_records):.2f}")

def generate_store_report(products, sales_records):
    """Show inventory, sales, revenue, low-stock and price-range details."""
    print("\n--- Store Report ---")
    product_count = len(products)
    total_stock = sum(product["stock"] for product in products)
    transaction_count = len(sales_records)
    revenue = sum(sale["total"] for sale in sales_records)
    low_stock = [product for product in products if product["stock"] < LOW_STOCK_LIMIT]
    print(f"Product count       : {product_count}")
    print(f"Total stock units   : {total_stock}")
    print(f"Transaction count  : {transaction_count}")
    print(f"Total revenue       : {CURRENCY} {revenue:.2f}")
    print("Products with fewer than 5 units:")
    if low_stock:
        for product in low_stock:
            print(f"  - {product['name']} (ID {product['id']}): {product['stock']} units")
    else:
        print("  None")
    if products:
        highest = max(products, key=lambda item: item["price"])
        lowest = min(products, key=lambda item: item["price"])
        print(f"Highest priced      : {highest['name']} ({CURRENCY} {highest['price']:.2f})")
        print(f"Lowest priced       : {lowest['name']} ({CURRENCY} {lowest['price']:.2f})")
    else:
        print("Highest/lowest priced: No products available.")

def display_menu():
    """Print the application menu."""
    print("\nSMART GROCERY STORE SYSTEM")
    for key, label in MENU_OPTIONS.items():
        print(f"{key}. {label}")

def main():
    """Run the menu until the user chooses Exit."""
    products = create_sample_products()
    sales_records = []
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_product(products)
        elif choice == "2":
            display_products(products)
        elif choice == "3":
            search_product_menu(products)
        elif choice == "4":
            update_product_stock(products)
        elif choice == "5":
            process_sale(products, sales_records)
        elif choice == "6":
            view_sales_records(sales_records)
        elif choice == "7":
            generate_store_report(products, sales_records)
        elif choice == "8":
            print("Thank you for using Smart Grocery Store System. Goodbye!")
            break
        else:
            print("Error: Please choose a menu option from 1 to 8.")

if __name__ == "__main__":
    main()

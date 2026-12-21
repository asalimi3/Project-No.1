
import csv

# Open the inventory CSV file
with open("inventory_data.csv", "r", newline="", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    print("PRODUCTS THAT NEED REORDERING")
    print("--------------------------------")

    for row in reader:
        try:
            product_id = row["product_id"].strip()
            category = row["category"].strip()

            stock_level = float(row["stock_level"])
            reorder_threshold = float(row["reorder_threshold"])

            # Check whether stock is below the reorder threshold
            if stock_level < reorder_threshold:
                print(f"Product ID: {product_id} | Category: {category}")

        except (ValueError, TypeError, KeyError):
            print("Warning: Invalid or missing inventory data:", row)



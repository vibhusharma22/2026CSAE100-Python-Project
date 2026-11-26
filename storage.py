import csv
import os

FILE_NAME = "products.csv"


def save_product(name, quantity, expiry_date, price):
    file_exists = os.path.exists(FILE_NAME)
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["name", "quantity", "expiry_date", "price"])
        writer.writerow([str(name).strip(), int(quantity), str(expiry_date).strip(), float(price)])


def read_products():
    products = []
    if not os.path.exists(FILE_NAME):
        return products
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if not row or not row.get("name"):
                continue
            products.append({
                "name": row["name"].strip(),
                "quantity": int(row["quantity"]),
                "expiry_date": row["expiry_date"].strip(),
                "price": float(row["price"]),
            })
    return products
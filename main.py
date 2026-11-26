from expiry_discount import convert_expiry_date, process_product
from storage import read_products, save_product

CANCEL_WORDS = {"q", "cancel"}


def display_menu():
    print("\n===== RETAIL EXPIRY & DISCOUNT SYSTEM =====")
    print("1. Add Product")
    print("2. View Inventory")
    print("3. Check Discounts")
    print("4. Exit")


def get_menu_choice():
    while True:
        choice = input("Enter your choice (1-4): ").strip()
        if choice.isdigit():
            value = int(choice)
            if 1 <= value <= 4:
                return value
            print("Invalid choice! Enter a number between 1 and 4.")
        else:
            print("Invalid input! Enter numbers only.")


def prompt_non_empty_string(label):
    while True:
        value = input(label).strip()
        if value.lower() in CANCEL_WORDS:
            return None
        if value:
            return value
        print("Input cannot be empty.")


def prompt_positive_int(label):
    while True:
        raw = input(label).strip()
        if raw.lower() in CANCEL_WORDS:
            return None
        try:
            value = int(raw)
            if value > 0:
                return value
            print("Enter a number greater than 0.")
        except ValueError:
            print("Invalid input! Enter a whole number.")


def prompt_positive_float(label):
    while True:
        raw = input(label).strip()
        if raw.lower() in CANCEL_WORDS:
            return None
        try:
            value = float(raw)
            if value > 0:
                return round(value, 2)
            print("Price must be greater than 0.")
        except ValueError:
            print("Invalid input! Enter a valid number.")


def prompt_expiry_date(label):
    while True:
        raw = input(label).strip()
        if raw.lower() in CANCEL_WORDS:
            return None
        try:
            parsed = convert_expiry_date(raw)
            return parsed.strftime("%d-%m-%Y")
        except ValueError as exc:
            print(exc)


def handle_add_product():
    print("\n--- ADD PRODUCT (type 'q' or 'cancel' to abort) ---")
    name = prompt_non_empty_string("Enter product name: ")
    if name is None:
        print("Product entry cancelled.")
        return

    quantity = prompt_positive_int("Enter quantity: ")
    if quantity is None:
        print("Product entry cancelled.")
        return

    expiry_date = prompt_expiry_date("Enter expiry date (DD-MM-YYYY): ")
    if expiry_date is None:
        print("Product entry cancelled.")
        return

    price = prompt_positive_float("Enter original price: ")
    if price is None:
        print("Product entry cancelled.")
        return

    save_product(name, quantity, expiry_date, price)
    print("Product saved successfully!")


def handle_view_inventory():
    print("\n--- INVENTORY ---")
    products = read_products()
    if not products:
        print("No products found in inventory.")
        return
    for index, item in enumerate(products, start=1):
        print(
            f"{index}. {item['name']} | Qty: {item['quantity']} | "
            f"Expiry: {item['expiry_date']} | Price: {item['price']:.2f}"
        )


def handle_check_discounts():
    print("\n--- EXPIRY & DISCOUNT REPORT ---")
    products = read_products()
    if not products:
        print("No products found to evaluate.")
        return
    for index, item in enumerate(products, start=1):
        try:
            info = process_product(item["expiry_date"], item["price"])
            print(
                f"{index}. {item['name']} | Status: {info['status']} | "
                f"Days Left: {info['remaining_days']} | Discount: {info['discount']}% | "
                f"Original: {info['original_price']:.2f} | Final: {info['final_price']:.2f}"
            )
        except ValueError as exc:
            print(f"{index}. {item['name']} | Error processing record: {exc}")


def run_cli():
    while True:
        display_menu()
        choice = get_menu_choice()
        if choice == 1:
            handle_add_product()
        elif choice == 2:
            handle_view_inventory()
        elif choice == 3:
            handle_check_discounts()
        elif choice == 4:
            print("\nThank you for using the system!")
            break


if __name__ == "__main__":
    run_cli()
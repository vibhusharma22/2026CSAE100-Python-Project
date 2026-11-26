import datetime


def convert_expiry_date(expiry_date):
    if isinstance(expiry_date, datetime.datetime):
        return expiry_date.date()
    if isinstance(expiry_date, datetime.date):
        return expiry_date
    try:
        return datetime.datetime.strptime(str(expiry_date).strip(), "%d-%m-%Y").date()
    except (ValueError, TypeError):
        raise ValueError("Invalid expiry date. Use DD-MM-YYYY format.")


def calculate_remaining_days(expiry_date, today=None):
    parsed_expiry = convert_expiry_date(expiry_date)
    parsed_today = datetime.date.today() if today is None else convert_expiry_date(today)
    return (parsed_expiry - parsed_today).days


def check_product_status(days):
    if days < 0:
        return "EXPIRED"
    elif days == 0:
        return "EXPIRES TODAY"
    elif days <= 5:
        return "CRITICAL"
    elif days <= 15:
        return "NEAR EXPIRY"
    return "SAFE"


def calculate_discount(days):
    if days <= 0:
        return 0
    elif days <= 5:
        return 50
    elif days <= 15:
        return 20
    return 0


def calculate_final_price(price, discount):
    if isinstance(price, bool) or isinstance(discount, bool):
        raise ValueError("Invalid price or discount")
    try:
        price = float(price)
        discount = float(discount)
    except (ValueError, TypeError):
        raise ValueError("Invalid price or discount")
    if price <= 0 or not 0 <= discount <= 100:
        raise ValueError("Invalid price or discount")
    return round(price * (1 - discount / 100), 2)


def process_product(expiry_date, original_price, today=None):
    if isinstance(original_price, bool):
        raise ValueError("Invalid price")
    try:
        original_price = float(original_price)
    except (ValueError, TypeError):
        raise ValueError("Invalid price")
    if original_price <= 0:
        raise ValueError("Price must be greater than zero")

    days = calculate_remaining_days(expiry_date, today)
    discount = calculate_discount(days)

    return {
        "remaining_days": days,
        "status": check_product_status(days),
        "discount": discount,
        "original_price": original_price,
        "final_price": calculate_final_price(original_price, discount),
    }
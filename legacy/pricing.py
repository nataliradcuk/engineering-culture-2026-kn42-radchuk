"""Order pricing calculation."""

BULK_QUANTITY = 10
BULK_DISCOUNT = 0.05

HIGH_ORDER_THRESHOLD = 1000
MEDIUM_ORDER_THRESHOLD = 500

CUSTOMER_DISCOUNTS = {
    "regular": (0.10, 0.05),
    "vip": (0.15, 0.10),
    "staff": (0.20, 0.15),
}

WELCOME_DISCOUNT = 0.05
SPRING_THRESHOLD = 300
SPRING_DISCOUNT = 50

DELIVERY_THRESHOLD = 800
NATIONAL_DELIVERY_FEE = 60
INTERNATIONAL_REDUCED_FEE = 100
INTERNATIONAL_DELIVERY_FEE = 150


def _calculate_subtotal(items):
    total = 0

    for item in items:
        if not (item["quantity"] > 0 and item["price"] > 0):
            continue

        line = item["price"] * item["quantity"]

        if item["quantity"] >= BULK_QUANTITY:
            line = line - line * BULK_DISCOUNT

        total += line

    return total


def _apply_customer_discount(total, customer_type):
    if customer_type not in CUSTOMER_DISCOUNTS:
        return total

    high_rate, medium_rate = CUSTOMER_DISCOUNTS[customer_type]

    if total > HIGH_ORDER_THRESHOLD:
        return total - total * high_rate

    if total > MEDIUM_ORDER_THRESHOLD:
        return total - total * medium_rate

    return total


def _apply_promo_discount(total, promo_code):
    if promo_code == "WELCOME":
        total = total - total * WELCOME_DISCOUNT

    if promo_code == "SPRING" and total > SPRING_THRESHOLD:
        total -= SPRING_DISCOUNT

    return total


def _calculate_delivery(total, region):
    if region == "local":
        return 0

    if region == "national":
        return 0 if total > DELIVERY_THRESHOLD else NATIONAL_DELIVERY_FEE

    if total > DELIVERY_THRESHOLD:
        return INTERNATIONAL_REDUCED_FEE

    return INTERNATIONAL_DELIVERY_FEE


def calculate_order_total(items, customer_type, promo_code, region):
    total = _calculate_subtotal(items)
    total = _apply_customer_discount(total, customer_type)
    total = _apply_promo_discount(total, promo_code)
    total += _calculate_delivery(total, region)

    if total < 0:
        total = 0

    return round(total, 2)

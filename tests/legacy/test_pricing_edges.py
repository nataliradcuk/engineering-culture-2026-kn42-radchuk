from legacy.pricing import calculate_order_total


def test_empty_order():
    assert calculate_order_total([], "regular", None, "local") == 0.0


def test_zero_quantity():
    items = [{"price": 100, "quantity": 0}]
    assert calculate_order_total(items, "regular", None, "local") == 0.0


def test_negative_quantity():
    items = [{"price": 100, "quantity": -2}]
    assert calculate_order_total(items, "regular", None, "local") == 0.0


def test_negative_price():
    items = [
        {"price": 100, "quantity": 1},
        {"price": -50, "quantity": 2},
    ]
    assert calculate_order_total(items, "regular", None, "local") == 100.0


def test_single_item():
    items = [{"price": 100, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "local") == 100.0


def test_nine_items_do_not_get_bulk_discount():
    items = [{"price": 50, "quantity": 9}]
    assert calculate_order_total(items, "regular", None, "local") == 450.0


def test_ten_items_get_bulk_discount():
    items = [{"price": 40, "quantity": 10}]
    assert calculate_order_total(items, "regular", None, "local") == 380.0


def test_regular_discount_at_500():
    items = [{"price": 500, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "local") == 500.0


def test_regular_discount_above_500():
    items = [{"price": 600, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "local") == 570.0


def test_regular_discount_at_1000():
    items = [{"price": 1000, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "local") == 950.0


def test_regular_discount_above_1000():
    items = [{"price": 1100, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "local") == 990.0


def test_vip_medium_discount():
    items = [{"price": 600, "quantity": 1}]
    assert calculate_order_total(items, "vip", None, "local") == 540.0


def test_staff_medium_discount():
    items = [{"price": 600, "quantity": 1}]
    assert calculate_order_total(items, "staff", None, "local") == 510.0


def test_staff_high_discount():
    items = [{"price": 1200, "quantity": 1}]
    assert calculate_order_total(items, "staff", None, "local") == 960.0


def test_unknown_customer_has_no_discount():
    items = [{"price": 1200, "quantity": 1}]
    assert calculate_order_total(items, "guest", None, "local") == 1200.0


def test_welcome_promo():
    items = [{"price": 200, "quantity": 1}]
    assert calculate_order_total(items, "regular", "WELCOME", "local") == 190.0


def test_spring_promo_above_threshold():
    items = [{"price": 400, "quantity": 1}]
    assert calculate_order_total(items, "regular", "SPRING", "local") == 350.0


def test_spring_promo_at_threshold():
    items = [{"price": 300, "quantity": 1}]
    assert calculate_order_total(items, "regular", "SPRING", "local") == 300.0


def test_national_delivery_at_threshold():
    items = [{"price": 800, "quantity": 1}]
    assert calculate_order_total(items, "guest", None, "national") == 860.0


def test_international_delivery_above_threshold():
    items = [{"price": 900, "quantity": 1}]
    assert calculate_order_total(items, "guest", None, "international") == 1000.0

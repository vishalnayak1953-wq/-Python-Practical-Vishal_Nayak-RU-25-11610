# Name: Vishal Nayak
# ERP ID / Identifier: RU-25-11610
# Unit: 2
# Question Number: 2.1 - Helper module for Modular Retail Inventory & Billing System


def add_to_cart(inventory, cart, code, quantity):
    """Validate stock and add an item to the cart."""
    if code not in inventory:
        raise KeyError('Product code not found.')
    if quantity <= 0:
        raise ValueError('Quantity must be greater than zero.')
    if quantity > inventory[code]['stock']:
        raise ValueError(f"Only {inventory[code]['stock']} unit(s) are available.")
    cart.append({'code': code, 'quantity': quantity})
    inventory[code]['stock'] -= quantity


def calculate_bill(inventory, cart, promotional_categories):
    """Calculate subtotal, category promotion, tier discount and GST."""
    subtotal = 0.0
    purchased_categories = set()
    for item in cart:
        product = inventory[item['code']]
        subtotal += product['price'] * item['quantity']
        purchased_categories.add(product['category'])

    matched_categories = purchased_categories.intersection(promotional_categories)
    category_discount = subtotal * 0.05 if matched_categories else 0.0

    if subtotal >= 5000:
        tier_rate = 0.15
    elif subtotal >= 2500:
        tier_rate = 0.10
    elif subtotal >= 1000:
        tier_rate = 0.05
    else:
        tier_rate = 0.0

    tier_discount = (subtotal - category_discount) * tier_rate
    taxable_amount = max(0.0, subtotal - category_discount - tier_discount)
    gst = taxable_amount * 0.18
    grand_total = taxable_amount + gst

    return {
        'subtotal': subtotal,
        'category_discount': category_discount,
        'tier_discount': tier_discount,
        'gst': gst,
        'grand_total': grand_total,
        'purchased_categories': purchased_categories,
        'matched_categories': matched_categories,
    }


def restore_cart_stock(inventory, cart):
    """Return reserved stock if the customer cancels checkout."""
    for item in cart:
        inventory[item['code']]['stock'] += item['quantity']

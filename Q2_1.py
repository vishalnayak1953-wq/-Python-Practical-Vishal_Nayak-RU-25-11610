# Name: Vishal Nayak
# ERP ID / Identifier: RU-25-11610
# Unit: 2
# Question Number: 2.1 - Modular Retail Inventory & Billing System

from datetime import datetime
import math
import billing_utils


inventory = {
    'P101': {'name': 'Keyboard', 'price': 850.0, 'stock': 12, 'category': 'Electronics'},
    'P102': {'name': 'Mouse', 'price': 450.0, 'stock': 20, 'category': 'Electronics'},
    'P103': {'name': 'Notebook Pack', 'price': 300.0, 'stock': 30, 'category': 'Stationery'},
    'P104': {'name': 'Backpack', 'price': 1250.0, 'stock': 8, 'category': 'Accessories'},
    'P105': {'name': 'USB Drive', 'price': 650.0, 'stock': 15, 'category': 'Electronics'},
}
promotional_categories = {'Electronics', 'Accessories'}
cart = []


def show_inventory():
    print('\nCode   Product             Category       Price      Stock')
    print('-' * 62)
    for code, item in inventory.items():
        print(f"{code:<6} {item['name']:<19} {item['category']:<14} "
              f"₹{item['price']:>7.2f}   {item['stock']:>3}")


def show_cart():
    if not cart:
        print('Cart is empty.')
        return
    print('\n--- Current Cart ---')
    for item in cart:
        product = inventory[item['code']]
        line_total = product['price'] * item['quantity']
        print(f"{product['name']}: {item['quantity']} × ₹{product['price']:.2f} = ₹{line_total:.2f}")


def checkout():
    if not cart:
        print('Add at least one item before checkout.')
        return
    bill = billing_utils.calculate_bill(inventory, cart, promotional_categories)
    print('\n' + '=' * 48)
    print('             PYTHON RETAIL STORE')
    print('Invoice time:', datetime.now().strftime('%d-%m-%Y %H:%M:%S'))
    print('=' * 48)
    for item in cart:
        product = inventory[item['code']]
        print(f"{product['name']:<20} {item['quantity']:>3} × ₹{product['price']:.2f}")
    print('-' * 48)
    print(f"Subtotal:                 ₹{bill['subtotal']:.2f}")
    print(f"Category discount:       -₹{bill['category_discount']:.2f}")
    print(f"Tier discount:           -₹{bill['tier_discount']:.2f}")
    print(f"GST (18%):                ₹{bill['gst']:.2f}")
    print(f"GRAND TOTAL:              ₹{bill['grand_total']:.2f}")
    print('Unique categories:', ', '.join(sorted(bill['purchased_categories'])))
    print('Promotional categories matched:', ', '.join(sorted(bill['matched_categories'])) or 'None')
    print('=' * 48)
    print('Thank you for shopping!')
    cart.clear()


def main():
    while True:
        print('\n=== RETAIL INVENTORY & BILLING ===')
        print('1. Show inventory')
        print('2. Add item to cart')
        print('3. View cart')
        print('4. Checkout and print invoice')
        print('5. Exit')
        choice = input('Choose an option: ').strip()
        if choice == '1':
            show_inventory()
        elif choice == '2':
            show_inventory()
            code = input('Enter product code: ').strip().upper()
            try:
                quantity = int(input('Enter quantity: '))
                billing_utils.add_to_cart(inventory, cart, code, quantity)
                print('Item added successfully.')
            except (ValueError, KeyError) as error:
                print('Unable to add item:', error)
        elif choice == '3':
            show_cart()
        elif choice == '4':
            checkout()
        elif choice == '5':
            billing_utils.restore_cart_stock(inventory, cart)
            print('Exiting. Unchecked cart items were returned to inventory.')
            break
        else:
            print('Invalid choice. Please try again.')


if __name__ == '__main__':
    main()

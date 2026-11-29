products = {
    1: {"name": "T-Shirt", "price": 250, "stock": 10},
    2: {"name": "Jeans", "price": 500, "stock": 8},
    3: {"name": "Shoes", "price": 1200, "stock": 5},
    4: {"name": "Backpack", "price": 750, "stock": 6},
    5: {"name": "Cap", "price": 150, "stock": 12}
}

cart = {}


def display_products():
    print("\n========== AVAILABLE PRODUCTS ==========")

    for key, product in products.items():
        print(f"{key}. {product['name']} - "
              f"₱{product['price']:.2f} "
              f"(Stock: {product['stock']})")

    print("========================================")


def add_to_cart():
    display_products()

    try:
        choice = int(input("\nEnter product number to add: "))

        if choice not in products:
            print("Invalid product selection!")
            return

        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        product = products[choice]

        if quantity > product["stock"]:
            print("Not enough stock available!")
            return

        if choice in cart:
            cart[choice] += quantity
        else:
            cart[choice] = quantity

        product["stock"] -= quantity

        print(f"\nSuccessfully added {quantity} "
              f"{product['name']}(s) to your cart!")

    except ValueError:
        print("Invalid input! Please enter numbers only.")


def remove_from_cart():
    if not cart:
        print("\nYour shopping cart is empty.")
        return

    display_cart()

    try:
        choice = int(input("\nEnter product number to remove: "))

        if choice not in cart:
            print("Product is not in your cart!")
            return

        quantity = int(input("Enter quantity to remove: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        if quantity > cart[choice]:
            print("You cannot remove more than the cart quantity.")
            return

        products[choice]["stock"] += quantity

        cart[choice] -= quantity

        if cart[choice] == 0:
            del cart[choice]

        print("\nProduct successfully removed from cart!")

    except ValueError:
        print("Invalid input! Please enter numbers only.")


def display_cart():
    print("\n========== YOUR SHOPPING CART ==========")

    if not cart:
        print("Your cart is empty.")
        return

    total = 0

    for key, quantity in cart.items():
        product = products[key]
        subtotal = product["price"] * quantity
        total += subtotal

        print(f"\nProduct: {product['name']}")
        print(f"Price: ₱{product['price']:.2f}")
        print(f"Quantity: {quantity}")
        print(f"Subtotal: ₱{subtotal:.2f}")

    print("\n----------------------------------------")
    print(f"TOTAL PRICE: ₱{total:.2f}")
    print("========================================")


while True:

    print("\n====== ONLINE SHOPPING CART SYSTEM ======")
    print("1. View Products")
    print("2. Add Product to Cart")
    print("3. Remove Product from Cart")
    print("4. View Shopping Cart")
    print("5. Checkout")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        display_products()

    elif choice == "2":
        add_to_cart()

    elif choice == "3":
        remove_from_cart()

    elif choice == "4":
        display_cart()

    elif choice == "5":
        if not cart:
            print("\nYour cart is empty. Add products first.")
        else:
            display_cart()
            print("\nThank you for shopping!")
            break

    elif choice == "6":
        print("\nThank you for using the Online Shopping Cart System!")
        break

    else:
        print("\nInvalid choice! Please select from 1 to 6.")

def main():
    print("Welcome to the Online Shopping Cart")
    cart = ShoppingCart()

    while True:
        print("\nSelect an option:")
        print("1. View products")
        print("2. Add item to cart")
        print("3. View shopping cart")
        print("4. Update item quantity")
        print("5. Remove item from cart")
        print("6. Checkout")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            cart.display_products()
        elif choice == "2":
            product_id = input("Enter Product ID to add: ").strip()
            quantity = int(input("Enter Quantity: ").strip())           
            if cart.add_item(product_id, quantity):
                print("Product added successfully.")
            else:
                print("Failed to add product.")
        elif choice == "3":
            cart.display_cart()
        elif choice == "4":
            product_id = input("Enter Product ID to update: ").strip()
            new_quantity = int(input("Enter new Quantity: ").strip())           
            if cart.update_quantity(product_id, new_quantity):
                print("Quantity updated successfully.")
            else:
                print("Failed to update.")
        elif choice == "5":
            product_id = input("Enter Product ID to remove: ").strip()
            if cart.remove_item(product_id):
                print("Removed successfully.")
            else:
                print("Failed to remove.")
        elif choice == "6":
            print("Checking out.")
            print(f"Total amount due: ${cart.get_total()}")
            print("Thank you for shopping with us.")
            break
        elif choice == "7":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Please try again.")
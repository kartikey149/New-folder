import json

# ------------------------------------------------------------------------------
# Product base class
# ------------------------------------------------------------------------------
class Product:
    def __init__(self, product_id: str, name: str, price: float, quantity_available: int):
        self._product_id = product_id
        self._name = name
        self._price = price
        self._quantity_available = quantity_available

    @property
    def product_id(self) -> str:
        return self._product_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def price(self) -> float:
        return self._price

    @property
    def quantity_available(self) -> int:
        return self._quantity_available

    @quantity_available.setter
    def quantity_available(self, value: int):
        if value < 0:
            raise ValueError("Quantity cannot be less than 0.")
        self._quantity_available = value

    def decrease_quantity(self, amount: int) -> bool:
        if amount <= 0 or amount > self._quantity_available:
            return False
        self._quantity_available -= amount
        return True

    def increase_quantity(self, amount: int) -> None:
        self._quantity_available += amount

    def display_details(self) -> str:
        return f"ID: {self._product_id}, Name: {self._name}, " \
               f"Price: ${self._price}, Available Quantity: {self._quantity_available}"

    def to_dict(self) -> dict:
        return {
            "type": "Product",
            "product_id": self._product_id,
            "name": self._name,
            "price": self._price,
            "quantity_available": self._quantity_available,
        }

# ------------------------------------------------------------------------------
# PhysicalProduct subclass
# ------------------------------------------------------------------------------
class PhysicalProduct(Product):
    def __init__(self, product_id: str, name: str, price: float, quantity_available: int, weight: float):
        super().__init__(product_id, name, price, quantity_available)
        self._weight = weight

    @property
    def weight(self) -> float:
        return self._weight

    def display_details(self) -> str:
        return f"ID: {self._product_id}, Name: {self._name}, " \
               f"Price: ${self._price}, Available Quantity: {self._quantity_available}, " \
               f"Weight: {self._weight}kg"

    def to_dict(self) -> dict:
        return {
            "type": "physical",
            "product_id": self._product_id,
            "name": self._name,
            "price": self._price,
            "quantity_available": self._quantity_available,
            "weight": self._weight,
        }

# ------------------------------------------------------------------------------
# DigitalProduct subclass
# ------------------------------------------------------------------------------
class DigitalProduct(Product):
    def __init__(self, product_id: str, name: str, price: float, quantity_available: int, download_link: str):
        super().__init__(product_id, name, price, quantity_available)
        self._download_link = download_link

    @property
    def download_link(self) -> str:
        return self._download_link

    def display_details(self) -> str:
        return f"ID: {self._product_id}, Name: {self._name}, " \
               f"Price: ${self._price}, Available Quantity: {self._quantity_available}, " \
               f"Download link: {self._download_link}"

    def to_dict(self) -> dict:
        return {
            "type": "digital",
            "product_id": self._product_id,
            "name": self._name,
            "price": self._price,
            "quantity_available": self._quantity_available,
            "download_link": self._download_link,
        }

# ------------------------------------------------------------------------------
# CartItem
# ------------------------------------------------------------------------------
class CartItem:
    def __init__(self, product: Product, quantity: int):
        self._product = product
        self._quantity = quantity

    @property
    def product(self) -> Product:
        return self._product

    @property
    def quantity(self) -> int:
        return self._quantity

    @quantity.setter
    def quantity(self, value: int):
        if value < 0:
            raise ValueError("Quantity cannot be less than 0.")
        self._quantity = value

    def calculate_subtotal(self) -> float:
        return self._product.price * self._quantity

    def __str__(self) -> str:
        return f"Item: {self._product.name}, Quantity: {self._quantity}, " \
               f"Price: ${self._product.price}, Subtotal: ${self.calculate_subtotal()}"

    def to_dict(self) -> dict:
        return {
            "product_id": self._product.product_id,
            "quantity": self._quantity,
        }

# ------------------------------------------------------------------------------
# ShoppingCart
# ------------------------------------------------------------------------------
class ShoppingCart:
    def __init__(self, product_catalog_file='products.json', cart_state_file='cart.json'):
        self._items = {}
        self._product_catalog_file = product_catalog_file
        self._cart_state_file = cart_state_file
        self._catalog = self._load_catalog()
        self._load_cart_state()

    def _load_catalog(self) -> dict:
        catalog = {}
        try:
            with open(self._product_catalog_file, "r") as f:
                data = json.load(f)
                for item in data:
                    if item['type'] == "physical":
                        product = PhysicalProduct(
                            item['product_id'], item['name'], item['price'], 
                            item['quantity_available'], item['weight']
                        )
                        catalog[item['product_id']] = product
                    elif item['type'] == "digital":
                        product = DigitalProduct(
                            item['product_id'], item['name'], item['price'], 
                            item['quantity_available'], item['download_link']
                        )
                        catalog[item['product_id']] = product
                    else:
                        product = Product(
                            item['product_id'], item['name'], item['price'], 
                            item['quantity_available']
                        )
                        catalog[item['product_id']] = product
        except FileNotFoundError:
            catalog = {}
        return catalog

    def _load_cart_state(self) -> None:
        try:
            with open(self._cart_state_file, "r") as f:
                data = json.load(f)
                for item in data:
                    product = self._catalog[item['product_id']]
                    self._items[item['product_id']] = CartItem(product, item['quantity'])

        except FileNotFoundError:
            self._items = {}

    def _save_catalog(self) -> None:
        with open(self._product_catalog_file, "w") as f:
            data = [prod.to_dict() for prod in self._catalog.values()]
            json.dump(data, f, indent=4)

    def _save_cart_state(self) -> None:
        with open(self._cart_state_file, "w") as f:
            data = [item.to_dict() for item in self._items.values()]
            json.dump(data, f, indent=4)

    def add_item(self, product_id: str, quantity: int) -> bool:
        if product_id not in self._catalog:
            print("Product not found.")
            return False

        product = self._catalog[product_id]
        if quantity <= 0 or quantity > product.quantity_available:
            print("Not enough stock.")
            return False

        if product.decrease_quantity(quantity):
            if product_id in self._items:
                self._items[product_id].quantity += quantity
            else:
                self._items[product_id] = CartItem(product, quantity)

            self._save_cart_state()
            self._save_catalog()
            return True
        return False

    def remove_item(self, product_id: str) -> bool:
        if product_id not in self._items:
            print("Product not in cart.")
            return False

        item = self._items.pop(product_id)
        item.product.increase_quantity(item.quantity)

        self._save_cart_state()
        self._save_catalog()
        return True

    def update_quantity(self, product_id: str, new_quantity: int) -> bool:
        if product_id not in self._items:
            print("Product not in the cart.")
            return False

        item = self._items[product_id]
        product = item.product

        if new_quantity == item.quantity:
            return True

        elif new_quantity == 0:
            return self.remove_item(product_id)

        elif new_quantity > item.quantity:
            additional = new_quantity - item.quantity
            if additional <= product.quantity_available:
                product.decrease_quantity(additional)
                item.quantity = new_quantity
                self._save_cart_state()
                self._save_catalog()
                return True
            else:
                print("Not enough stock.")
                return False

        elif new_quantity < item.quantity:
            release = item.quantity - new_quantity
            product.increase_quantity(release)
            item.quantity = new_quantity
            self._save_cart_state()
            self._save_catalog()
            return True

        return False

    def get_total(self) -> float:
        return sum(item.calculate_subtotal() for item in self._items.values())    

    def display_cart(self) -> None:
        print("\nShopping Cart:")
        for item in self._items.values():
            print(item)
        print(f"Grand total: ${self.get_total()}\n")

    def display_products(self) -> None:
        print("\nProduct Catalog:")
        for product in self._catalog.values():
            print(product.display_details()) 
        print()


# ------------------------------------------------------------------------------
# main console
# ------------------------------------------------------------------------------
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


if __name__ == "__main__":
    main()

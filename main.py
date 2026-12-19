
cat = dict(product_id = 101, product_name = "Cat Sticker", price = 30, stock = 50)
dog = dict(product_id = 102, product_name = "Dog Sticker", price = 30, stock = 40)
keychain = dict(product_id = 103, product_name = "Acrylic Keychain", price = 150, stock = 20)
art_print = dict(product_id = 104, product_name = "Art Print", price = 100, stock = 25)
bookmark = dict(product_id = 105, product_name = "Bookmark", price = 50, stock = 30)

test_data = [cat, dog, keychain, art_print, bookmark]

cart = {
    101: 2,
    103: 1
}


def display_products(products: list[dict[str, int | str]]) -> None:
    
    print("======PRODUCTS======")
    print(f"{'ID':<15}{'NAME':<15}{'PRICE':>15}{'STOCK':>15}")
    
    for product in products:
        print(f"{product["product_id"]:<15}{product["product_name"]:<15}{product["price"]:>15}{product["stock"]:>15}")
        
def display_menu() -> None:
    print("1. View products")
    print("2. Add product to cart")
    print("3. View cart")
    print("4. Exit")
    
    
def find_product(
    products: list[dict[str, int | str]],
    product_id: int
) -> dict[str, int | str] | None:
    for product in products:
        if product["product_id"] == product_id:
            return product
        
    return None
        
def add_to_cart(
    products: list[dict[str, int | str]],
    cart: dict[int, int],
    product_id: int
) -> bool:
    
    product = find_product(products, product_id) #output is a dict
    
    if product is None:
        return False
    
    prod_id = product["product_id"]

    if prod_id in cart:
        cart[prod_id] = cart[prod_id] + 1
        # print(cart[prod_id])
    else:
        cart[prod_id] = 1
        # print(cart[prod_id])
        
    return True
        

def display_cart(
    products: list[dict[str, int | str]],
    cart: dict[int, int]
) -> None:

    if not cart: #cart == {}, empty dict evaluates to False
        print("Cart is empty.")
    else:
        print("====== SHOPPING CART ======")
        print(f"{'ID':<15}{'PRODUCT':<30}{'QUANTITY':<10}")
        
        for key in cart:
            product = find_product(products, key)
            if product is not None:
                print(f"{key:<15}{product["product_name"]:<30}{cart[key]:<10}")
            
# display_cart(test_data, cart)



def main(products: list[dict[str, int | str]], cart: dict[int, int]) -> None:
    
    while True:   
        display_menu()
        
        user_input = input("Enter your choice: ")
        if user_input not in ['1', '2', '3', '4']:
            print("")
            print("Invalid key")
            print("")
        elif user_input == '4':
            break
        elif user_input == '1':
            display_products(products)
        elif user_input == '2':
            try:
                prod_id = int(input("Enter product ID: "))
            except ValueError:
                print("Invalid input")
                continue
            add = add_to_cart(products, cart, prod_id)
            if not add:
                print("This product does not exist")
            else:
                print("Product added to cart")
        elif user_input == '3':
            display_cart(products, cart)
            
        
    print("Goodbye!")
    
            
main(test_data, cart)

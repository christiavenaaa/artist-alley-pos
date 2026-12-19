
cat = dict(product_id = 101, product_name = "Cat Sticker", price = 30, stock = 50)
dog = dict(product_id = 102, product_name = "Dog Sticker", price = 30, stock = 40)
keychain = dict(product_id = 103, product_name = "Acrylic Keychain", price = 150, stock = 20)
art_print = dict(product_id = 104, product_name = "Art Print", price = 100, stock = 25)
bookmark = dict(product_id = 105, product_name = "Bookmark", price = 50, stock = 30)

test_data = [cat, dog, keychain, art_print, bookmark]


def display_products(products: list[dict[str, int | str]]) -> None:
    
    print("======PRODUCTS======")
    print(f"{'ID':<15}{'NAME':<15}{'PRICE':>15}{'STOCK':>15}")
    
    for product in products:
        print(f"{product["product_id"]:<15}{product["product_name"]:<15}{product["price"]:>15}{product["stock"]:>15}")
        
        

display_products(test_data)


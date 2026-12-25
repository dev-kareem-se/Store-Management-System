from store_data import products, product_fields, operators

# Add A Product
def add_product(name, price, quantity):
        new_product = [name, price, quantity]
        products.append(new_product)

# Check Product Availability
def is_product_name_available(new_product_name):
    for product in range(len(products)):
        if new_product_name == products[product][0]:
            return False
    return True
# Show Products
def show_products():
    for index, product in enumerate(products, start=1):
        print(f"[{index}], {product}")


# Filter Products : Name & Price
def filter_products(**kwargs):
        found = False
        for product in products:
            match = False
            for key, value in kwargs.items():
                if key not in product_fields:
                    continue
                if product[product_fields[key]] == value:
                    match = True
                    break
            if match or not kwargs:
                print(product)
                found = True
        if not found:
            print("No matching products found!")

# Filter Product : Quantity
def filter_products_by_quantity(input_quantity, user_operator):
    filter_result = filter(
        lambda product: operators[user_operator](product[2], input_quantity),
        products
    )
    print(list(filter_result))

    # Get Product Names
def show_product_names():
    product_names = map(lambda item: product[0], products)
    for index, product in enumerate(product_names, start=1):
        print(f"[{index}] {product}")

# Update Products
def update_product(product_name):
    for product in range(len(products)):
        if product_name == products[product][0]:
            user_product_update = input(f"What do you want to update : {products[product]} \n"
                                          f" Name, Price, Quantity\n").strip().capitalize()
            if user_product_update == "Name":
                newname = input("Type New Name: \n").strip().capitalize()
                result = is_product_name_available(newname)
                if result == True:
                    products[product][0] = newname
                    for index in range(len(products)):
                        print(f"{[index + 1]} {products[index]}")
                        print("Product Updated! \n ")
                else:
                    print("This name is not available!")
            elif user_product_update == "Price":
                new_price = int(input("Type New Price: \n"))
                products[product][1] = new_price
                for index in range(len(products)):
                    print(f"{[index + 1]} {products[index]}")
                print("Product Updated! \n ")
            elif user_product_update == "Quantity":
                new_quantity = int(input("Type New Quantity: \n"))
                products[product][2] = new_quantity
                for update in range(len(products)):
                    print(f"{[update + 1]} {products[update]}")
                print("Product Updated! \n ")
            else:
                print("Your Choice Is Not Correct! Another Try!")
            break
    else:
        print("There is no product in this name!")


# Search Product
def search_product(product_name):
    for product in range(len(products)):
        if product_name == products[product][0]:
            return products[product]
    else:
        return None


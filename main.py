from store_data import operations, products

from product_functions import (
    add_product,
    is_product_name_available,
    show_products,
    filter_products,
    filter_products_by_quantity,
    show_product_names,
    update_product,
    search_product
)

from report_functions import (
    generate_inventory_report,
    get_stock_reports
)

# Printing Operations
def show_operations():
    for index, operation in enumerate(operations, start=1):
        print(f"[{index}] {operation}")

# To Still Run
program = True
while program:
    # User Input
    user_operation = input("Choose An Operation : \n").strip().capitalize()
    # Show All Products
    if user_operation in (operations[0], "1", "Show"):
       show_products()
    # Add New Product
    elif user_operation in (operations[1], "2", "Add"):
        product_name = input("Type The New Product :\n").strip().capitalize()
        product_check_result = is_product_name_available(product_name)

        if product_check_result:
            new_product_price = int(input("Type The Price :\n"))
            new_product_quantity = int(input("Type The Quantity :\n"))
            add_product(product_name, new_product_price, new_product_quantity)
            print(f"Product Added!")
        else:
            print("There is a product in this name!")
    # Check Product Availability
    elif user_operation in (operations[2], "3", "Check"):
        product_name = input("Type Product Name:\n").strip().capitalize()
        result = is_product_name_available(product_name)

        if not result:
            print("Product Exists!")
        else:
            print("Product Not Found!")
    # Search Product
    elif user_operation in (operations[3], "4", "Search"):
        product_name = input("Type Product Name: \n").strip().capitalize()
        search_result = search_product(product_name)
        if search_result is None:
            print("There is no product in this name!")
        else:
            print(f"Found => {search_result}")
    # Filter Product
    elif user_operation in (operations[4], "5", "Filter 1"):
        input_name = input("Name: ").capitalize().strip()
        input_price = input("Price: ").strip()
        input_dict  = {}

        # Assigment to dict
        if input_name != "":
            input_dict["name"] = input_name
        if input_price != "":
            input_dict["price"] = int(input_price)
        # Unpacking dict
        filter_products(**input_dict)

    # Filter By Quantity
    elif user_operation in (operations[5], "6", "Filter 2"):
        input_quantity = input("Quantity: ").strip()
        user_operator = input("Operator (Greater (>), Lower (<), Equal(==)): ").strip()
        filter_products_by_quantity(int(input_quantity), user_operator)

    # Product Names
    elif user_operation in (operations[6], "7", "Products"):
        print("------- Product Names -------\n")
        show_product_names()

    # Update Product
    elif user_operation in (operations[7], "8", "Update"):
        product_name = input("Type Product Name: \n").strip().capitalize()
        update_product(product_name)
        is_product_name_available(product_name)

    # Delete Product
    elif user_operation in (operations[8], "9", "Delete"):
        userDelete = input("Type Product Name: \n").strip().capitalize()
        for i in range(len(products)):
            if userDelete == products[i][0]:
                products.pop(i)
                print("The Product Deleted!")
                for item in range(len(products)):
                    print(f"{[item + 1]} {products[item]}")
                break
        else:
            print("There is no product in this name!")
    # Show Operations
    elif user_operation in (operations[9], "10", "Operations"):
        show_operations()
    # Reports
    elif user_operation in (operations[10], "11", "Report"):
        for report in get_stock_reports():
            print(report)

    # Inventory Report
    elif user_operation in (operations[11], "12", "Inventory"):
        generate_inventory_report()

    # Exit
    elif user_operation in (operations[12], "13", "Exit"):
        print("Exits!")
        program = False
    else:
        print("Your Type Is Not Correct!")
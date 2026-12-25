products = [
    ["Laptop", 800, 5],
    ["Mouse", 15, 20],
    ["Keyboard", 30, 10],
    ["Monitor", 200, 7],
    ["Headphones", 50, 12]
]

product_fields = {
    "name": 0,
    "price": 1,
    "quantity": 2
}

operations = [
    "Show all products",
    "Add new product",
    "Check Product Availability",
    "Search product",
    "Filter Products By (Name or Price)",
    "Filter Products By (Quantity)",
    "Get Product Name",
    "Update product",
    "Delete product",
    "Show Operations",
    "Report Products",
    "Generate Inventory Report",
    "Exit"
]

operators = {
    ">": lambda product_quantity, target_quantity: product_quantity > target_quantity,
    "<": lambda product_quantity, target_quantity: product_quantity < target_quantity,
    "==": lambda product_quantity, target_quantity: product_quantity == target_quantity
}
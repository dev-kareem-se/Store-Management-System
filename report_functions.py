from store_data import products
from functools import reduce


# Inventory Report
def generate_inventory_report():
    # Total Prices
    inventory_value = map (
        lambda product: product[1] * product[2], products
    )
    total_inventory_value = reduce(
        lambda accumulated_value, next_value: accumulated_value + next_value,
        inventory_value
    )

    # Total Products
    products_count = len(products)

    # Total Quantity
    quantities = map(
        lambda product: product[2], products
    )

    total_quantity = reduce(
        lambda accumulated, current: accumulated + current,
        quantities
    )
    report = (f"----- Inventory Report -----\nTotal Inventory: {total_inventory_value} \n"
              f"Total Products: {products_count} \n"
              f"Total Quantities: {total_quantity}")

    with open("inventory_report.txt", "w") as file:
        file.write(report)

    with open("inventory_report.txt", "r") as file:
        content = file.read()
        print(content)


# Show Reports
def get_stock_reports():
    reports = []
    for product in range(len(products)):
       if products[product][2] == 0:
          reports.append("Finished")
       elif products[product][2] < 5:
          reports.append("This Product is Lower than 5")
       else:
          reports.append(f"{products[product][0]} => {products[product][2]} => Still available")
    return reports
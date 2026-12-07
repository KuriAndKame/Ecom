import csv
from collections import Counter


def load_orders(file_path):
    orders = []
    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            orders.append({
                "order_id": row["order_id"],
                "product": row["product"],
                "price": float(row["price"]),
                "quantity": int(row["quantity"])
            })
    return orders


def get_completed_orders(orders):
    return filter(lambda order: order["status"] == "delivered", orders)


def calculate_revenue(orders):
    return sum(
        map(lambda order: order["price"] * order["quantity"],
            filter(lambda order: order["status"] == "delivered", orders))
    )


def get_best_selling_products(orders):
    product_sales = Counter()
    for order in orders:
        if order["status"] == "delivered":
            product_sales[order["product"]] += order["quantity"]
    return list(map(lambda x: {"product": x[0], "sold": x[1]}, product_sales.most_common()))


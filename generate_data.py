def generate_data(orders):

    total_revenue = sum(
        map(
            lambda order: order["price"] * order["quantity"],
            orders
        )
    )

    total_items_sold = sum(
        map(
            lambda order: order["quantity"],
            orders
        )
    )

    average_item_price = total_revenue / total_items_sold if total_items_sold > 0 else 0

    most_expensive_order = max(
        map(
            lambda order: order["price"] * order["quantity"],
            orders
        ), default=0)

    return {
        "total_revenue": total_revenue,
        "total_items_sold": total_items_sold,
        "average_item_price": average_item_price,
        "most_expensive_order": most_expensive_order
    }



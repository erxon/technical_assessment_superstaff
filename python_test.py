def sales_transactions_aggregator(sales_transactions):
    aggregated_sales = {}

    for i in range(0, len(sales_transactions)):
        transaction = sales_transactions[i]

        product = transaction["product"]
        quantity = transaction["quantity"]

        print(product, quantity)

        if product in aggregated_sales:
            aggregated_sales[product] = aggregated_sales[product] + quantity
        else:
            aggregated_sales[product] = quantity

    return aggregated_sales


transactions = [
    {"product": "apple", "quantity": 10},
    {"product": "banana", "quantity": 5},
    {"product": "apple", "quantity": 3},
    {"product": "orange", "quantity": 8},
    {"product": "banana", "quantity": 2},
]

print(sales_transactions_aggregator(transactions))

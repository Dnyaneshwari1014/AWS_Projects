import csv
from io import StringIO


def process_csv(csv_content):
    """
    Read CSV data and calculate total sales
    grouped by product.
    """
    reader = csv.DictReader(StringIO(csv_content))
    results = {}

    for row in reader:
        product = row["product"]
        quantity = int(row["quantity"])
        price = float(row["price"])

        sales = quantity * price
        results[product] = results.get(product, 0) + sales

    return results

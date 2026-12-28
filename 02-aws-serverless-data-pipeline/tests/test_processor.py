import unittest
from src.processor import process_csv


class TestProcessor(unittest.TestCase):

    def test_sales_calculation(self):
        csv_data = """product,quantity,price
Laptop,2,55000
Mobile,5,15000
Laptop,1,55000
"""

        result = process_csv(csv_data)

        self.assertEqual(result["Laptop"], 165000)
        self.assertEqual(result["Mobile"], 75000)

    def test_empty_csv(self):
        csv_data = "product,quantity,price\n"

        result = process_csv(csv_data)

        self.assertEqual(result, {})


if __name__ == "__main__":
    unittest.main()

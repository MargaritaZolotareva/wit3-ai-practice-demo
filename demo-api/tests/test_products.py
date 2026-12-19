import json
import unittest
import urllib.request


class TestProducts(unittest.TestCase):

    def get_product_ids(self, page):
        url = f"http://localhost:8000/products?page={page}&size=2"

        with urllib.request.urlopen(url, timeout=10) as response:
            products = json.load(response)

        return [product["id"] for product in products]

    def test_first_page(self):
        self.assertEqual(self.get_product_ids(1), [1, 2])

    def test_second_page(self):
        self.assertEqual(self.get_product_ids(2), [3, 4])


if __name__ == "__main__":
    unittest.main()
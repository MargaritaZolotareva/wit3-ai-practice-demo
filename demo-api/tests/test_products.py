import json
import unittest
import urllib.error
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

    def test_get_product_1(self):
        url = "http://localhost:8000/products/1"
        with urllib.request.urlopen(url, timeout=10) as response:
            self.assertEqual(response.status, 200)
            product = json.load(response)
            self.assertEqual(product["id"], 1)
            self.assertIn("name", product)
            self.assertIn("price", product)
            self.assertIn("stock", product)

    def test_get_product_999999(self):
        url = "http://localhost:8000/products/999999"

        with self.assertRaises(urllib.error.HTTPError) as context:
            urllib.request.urlopen(url, timeout=10)

        with context.exception as response:
            self.assertEqual(response.code, 404)
            self.assertEqual(
                json.load(response)["detail"],
                "Product not found"
            )

    def test_search_products(self):
        url = "http://localhost:8000/products/search?name=Mechanical"
        with urllib.request.urlopen(url, timeout=10) as response:
            products = json.load(response)
            self.assertGreater(len(products), 0)
            for product in products:
                self.assertIn("id", product)
                self.assertIn("name", product)
                self.assertIn("price", product)


if __name__ == "__main__":
    unittest.main()

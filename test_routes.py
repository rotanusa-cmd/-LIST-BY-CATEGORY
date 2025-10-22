import unittest
import logging
from flask_api import status
from tests.factories import ProductFactory  

BASE_URL = "/products"

class TestProductRoutes(unittest.TestCase):


    def test_query_by_category(self):
     
   
        products = self._create_products(10)
        category = products[0].category

 
        found = [p for p in products if p.category == category]
        found_count = len(found)
        logging.debug("Found %d Products in Category %s", found_count, category.name)

   
        response = self.client.get(
            BASE_URL, query_string=f"category={category.name}"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        data = response.get_json()
        self.assertEqual(len(data), found_count)

     
        for product in data:
            self.assertEqual(product["category"], category.name)

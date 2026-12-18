import unittest
from check_catalog import validate

class CatalogTests(unittest.TestCase):
    def test_references(self):
        self.assertEqual(validate(), [])

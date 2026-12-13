import unittest
from cart import total

class TestCart(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(total([]), 0)
    def test_two_items(self):
        self.assertEqual(total([10, 5]), 15)
    def test_discount(self):
        self.assertEqual(total([10, 5], code="SAVE5"), 10)

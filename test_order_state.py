import unittest
from order_state import State, advance

class OrderTests(unittest.TestCase):
    def test_payment_required(self):
        with self.assertRaises(ValueError):
            advance(State.PENDING, State.CONFIRMED)
    def test_confirm(self):
        self.assertEqual(advance(State.PENDING, State.CONFIRMED, verified_payment=True), State.CONFIRMED)
    def test_delivery(self):
        self.assertEqual(advance(State.PREPARING, State.DELIVERED), State.DELIVERED)
    def test_invalid_skip(self):
        with self.assertRaises(ValueError):
            advance(State.PENDING, State.DELIVERED)
    def test_idempotency(self):
        self.assertEqual(advance(State.DELIVERED, State.DELIVERED), State.DELIVERED)

if __name__ == "__main__":
    unittest.main()

import unittest
from engine import FIELDS, validate


class ValidationTests(unittest.TestCase):
    def test_valid_invoice(self):
        data = {k: {"value": "10", "page": 1, "quote": "10", "confidence": .91} for k in FIELDS}
        data["subtotal"]["value"] = "8"
        data["tax"]["value"] = "2"
        self.assertEqual(validate(data, 1), [])

    def test_flags_unsupported_and_inconsistent(self):
        data = {k: {"value": "10", "page": 2, "quote": "", "confidence": .4} for k in FIELDS}
        issues = validate(data, 1)
        self.assertIn("total: invalid page", issues)
        self.assertIn("subtotal + tax differs from total", issues)


if __name__ == "__main__":
    unittest.main()

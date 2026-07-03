"""
Tests for RhalenPass generator.
"""
import unittest
from rhalenpass.generator import PasswordGenerator

class TestGenerator(unittest.TestCase):
    
    def test_length(self):
        gen = PasswordGenerator(length=20)
        pwd = gen.generate()
        self.assertEqual(len(pwd), 20)

    def test_complexity(self):
        gen = PasswordGenerator(length=10)
        pwd = gen.generate()
        
        has_lower = any(c.islower() for c in pwd)
        has_upper = any(c.isupper() for c in pwd)
        has_digit = any(c.isdigit() for c in pwd)
        has_special = any(not c.isalnum() for c in pwd)
        
        self.assertTrue(has_lower)
        self.assertTrue(has_upper)
        self.assertTrue(has_digit)
        self.assertTrue(has_special)

    def test_minimum_length(self):
        gen = PasswordGenerator(length=3)
        with self.assertRaises(ValueError):
            gen.generate()

if __name__ == '__main__':
    unittest.main()

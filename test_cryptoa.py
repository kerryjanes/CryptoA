# test_cryptoa.py
"""
Tests for CryptoA module.
"""

import unittest
from cryptoa import CryptoA

class TestCryptoA(unittest.TestCase):
    """Test cases for CryptoA class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoA()
        self.assertIsInstance(instance, CryptoA)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoA()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

# test_safespark.py
"""
Tests for SafeSpark module.
"""

import unittest
from safespark import SafeSpark

class TestSafeSpark(unittest.TestCase):
    """Test cases for SafeSpark class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = SafeSpark()
        self.assertIsInstance(instance, SafeSpark)
        
    def test_run_method(self):
        """Test the run method."""
        instance = SafeSpark()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

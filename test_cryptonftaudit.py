# test_cryptonftaudit.py
"""
Tests for CryptoNFTAudit module.
"""

import unittest
from cryptonftaudit import CryptoNFTAudit

class TestCryptoNFTAudit(unittest.TestCase):
    """Test cases for CryptoNFTAudit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTAudit()
        self.assertIsInstance(instance, CryptoNFTAudit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTAudit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

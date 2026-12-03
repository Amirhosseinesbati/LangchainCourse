import unittest
from shared.environment import supported_python

class EnvironmentTests(unittest.TestCase):
    def test_python_312_is_supported(self):
        self.assertTrue(supported_python((3, 12)))

    def test_python_313_is_supported(self):
        self.assertTrue(supported_python((3, 13)))

    def test_older_python_is_not_supported(self):
        self.assertFalse(supported_python((3, 11)))

    def test_untested_newer_version_is_not_supported(self):
        self.assertFalse(supported_python((3, 14)))

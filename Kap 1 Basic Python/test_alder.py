import unittest

from alder import kjøretøy

class TestKjøretøy(unittest.TestCase):

    def test_17(self):
        exp = "moped"
        res = kjøretøy(17)
        self.assertEqual(res, exp)

    def test_18(self):
        exp = "bil"
        res = kjøretøy(18)
        self.assertEqual(res, exp)



if __name__ == "__main__":
    unittest.main()
    

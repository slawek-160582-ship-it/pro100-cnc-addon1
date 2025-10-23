import unittest
from nesting.guillotine import GuillotineBin

class TestGuillotine(unittest.TestCase):
    def test_place(self):
        bin = GuillotineBin(100,100)
        r1 = bin.place(50,50)
        r2 = bin.place(50,50)
        self.assertIsNotNone(r1)
        self.assertIsNotNone(r2)
        self.assertEqual(len(bin.placed), 2)

if __name__ == '__main__':
    unittest.main()

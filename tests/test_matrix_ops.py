import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from matrix_ops import add, multiply, transpose

class MatrixTests(unittest.TestCase):
    def test_operations(self):
        self.assertEqual(add([[1, 2]], [[3, 4]]), [[4, 6]])
        self.assertEqual(transpose([[1, 2], [3, 4]]), [[1, 3], [2, 4]])
        self.assertEqual(multiply([[1, 2]], [[3], [4]]), [[11]])
    def test_invalid_dimensions(self):
        with self.assertRaises(ValueError): add([[1]], [[1, 2]])
        with self.assertRaises(ValueError): multiply([[1, 2]], [[1, 2]])

if __name__ == "__main__": unittest.main()

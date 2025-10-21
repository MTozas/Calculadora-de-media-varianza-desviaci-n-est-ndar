import unittest
from mean_var_std import calculate
import math

def approx_equal(a, b, rel_tol=1e-9, abs_tol=1e-9):
    return math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol)

def compare_nested(n1, n2):
    if isinstance(n1, list) and isinstance(n2, list):
        if len(n1) != len(n2):
            return False
        for x, y in zip(n1, n2):
            if not compare_nested(x, y):
                return False
        return True
    else:
        try:
            return approx_equal(float(n1), float(n2))
        except Exception:
            return n1 == n2

class TestMeanVarStd(unittest.TestCase):
    def test_example(self):
        data = [0,1,2,3,4,5,6,7,8]
        expected = {
          'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0],
          'variance': [[6.0, 6.0, 6.0], [0.6666666666666666, 0.6666666666666666, 0.6666666666666666], 6.666666666666667],
          'standard deviation': [[2.449489742783178, 2.449489742783178, 2.449489742783178], [0.816496580927726, 0.816496580927726, 0.816496580927726], 2.581988897471611],
          'max': [[6, 7, 8], [2, 5, 8], 8],
          'min': [[0, 1, 2], [0, 3, 6], 0],
          'sum': [[9, 12, 15], [3, 12, 21], 36]
        }

        result = calculate(data)
        self.assertEqual(set(result.keys()), set(expected.keys()))
        for key in expected:
            self.assertTrue(compare_nested(result[key], expected[key]), msg=f"Mismatch in {key}")

    def test_value_error(self):
        with self.assertRaises(ValueError):
            calculate([1,2,3,4,5,6,7,8])  # menos de 9 elementos

if __name__ == '__main__':
    unittest.main()

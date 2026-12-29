import unittest
from homeworks import calculate_tress


class TestCalculateTreesPositive(unittest.TestCase):

    def test_calculate_tress_positive(self):
        value = calculate_tress(4)
        assert value == 15, f"Очікували 15, отримали {value}"

    def test_calculate_tress_another_positive(self):
        value = calculate_tress(10)
        assert value == 33, f"Очікували 33, отримали {value}"


class TestCalculateTreesNegative(unittest.TestCase):

    def test_calculate_tress_negative(self):
        value = calculate_tress(4)

        assert value == 15, f"Впало, бо очікували 10, а отримали {value}"
if __name__ == "main":
    unittest.main()

from homeworks import calculate_pages
class TestCalculatePages(unittest.TestCase):

    def test_calculate_pages_positive(self):
        self.assertEqual(calculate_pages(232, 8), 29)

    def test_calculate_pages_with_remainder(self):
        self.assertEqual(calculate_pages(233, 8), 30)

    def test_calculate_pages_zero_images(self):
        self.assertEqual(calculate_pages(0, 8), 0)

    def test_calculate_pages_negative_images(self):
        with self.assertRaises(ValueError):
            calculate_pages(-5, 8)

from homeworks import get_string_value
class TestGetStringValue(unittest.TestCase):

    def test_get_string_value_positive(self):
        value = get_string_value(['1', 2, 'Python', True])
        self.assertEqual(value, ['1', 'Python'])

    def test_get_string_value_empty_list(self):
        self.assertEqual(get_string_value([]), [])

    def test_get_string_value_only_strings(self):
        self.assertEqual(
            get_string_value(['Hello', 'Python', 'World']),
            ['Hello', 'Python', 'World']
        )

    def test_get_string_value_without_strings(self):
        self.assertEqual(get_string_value([1, 2, True, 3.5]), [])

    def test_get_string_value_mixed_types(self):
        self.assertEqual(
            get_string_value([1, 'Apple', False, 'Pear', 5, 'Plum']),
            ['Apple', 'Pear', 'Plum']
        )
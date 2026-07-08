import unittest
from maths import add


class TestAdd(unittest.TestCase):

    def test_pytest_is_running(self):
        self.assertTrue(True)

    # Happy Path
    def test_two_whole_numbers_add_together_correctly(self):
        # Arrange
        number1 = 10
        number2 = 20
        expected = 30
        # Act
        result = add(number1, number2)
        # Assert
        self.assertEqual(expected, result)

    # Edge cases
    # Big numbers, negative numbers, decimals
    def test_two_large_numbers_give_correct_result(self):
        self.assertEqual(2_000_000, add(1_000_000, 1_000_000))

    def test_pairs_of_numbers_add_together_correctly(self):
        cases = (
            (-200, -100, -100),
            (3_000_010, 3_000_000, 10),
            (2, -5, 7),
        )
        for expected, number1, number2 in cases:
            with self.subTest(number1=number1, number2=number2):
                self.assertEqual(expected, add(number1, number2))

    def test_two_decimals_add_correctly(self):
        self.assertAlmostEqual(0.3, add(0.1, 0.2))

    # Errors
    def test_add_fails_when_adding_strings(self):
        with self.assertRaises(TypeError):
            add("1", "2")  # "12"

    def test_add_fails_when_adding_non_numbers(self):
        cases = (
            ([], []),
            ("", []),
            ((), ""),
            (None, None),
            (True, True),
        )
        for number1, number2 in cases:
            with self.subTest(number1=number1, number2=number2):
                with self.assertRaises(TypeError):
                    add(number1, number2)


if __name__ == "__main__":
    unittest.main()
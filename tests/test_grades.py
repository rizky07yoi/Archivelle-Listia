import unittest
from modules.grades import letter_grade


class TestLetterGrade(unittest.TestCase):
    def test_grade_boundaries(self):
        self.assertEqual(letter_grade(100), "A")
        self.assertEqual(letter_grade(85), "A")
        self.assertEqual(letter_grade(84.9), "B")
        self.assertEqual(letter_grade(75), "B")
        self.assertEqual(letter_grade(65), "C")
        self.assertEqual(letter_grade(50), "D")
        self.assertEqual(letter_grade(49.9), "E")


if __name__ == "__main__":
    unittest.main()

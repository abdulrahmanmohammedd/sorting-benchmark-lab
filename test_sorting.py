import unittest
from sorting import insertion_sort, merge_sort, quick_sort

class TestSorting(unittest.TestCase):
    def setUp(self):
        self.cases = [
            [],
            [1],
            [5, 2, 9, 1, 5, 6],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1],
            [-3, 0, -1, 4, 2]
        ]

    def test_all_sorts(self):
        for case in self.cases:
            expected = sorted(case)
            self.assertEqual(insertion_sort(case), expected)
            self.assertEqual(merge_sort(case), expected)
            self.assertEqual(quick_sort(case), expected)

if __name__ == '__main__':
    unittest.main()
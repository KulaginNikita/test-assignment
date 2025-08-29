### Классическая задача с Leetcode, подход к решению:
#   Сортируем список интервалов по началу интервалов для соблюдения гарантии того, что каждый следующий интерваал в списке начинается точно не раньше предыдущего
#   В отсортированном списке проходим по всем интервалам:
#       1. Если интервалы пересекаются, то "удлиняем" текущий интервал;
#       2. Если не пересекаются, то фиксируем концы текущного интервала и переходим к следующему.

import unittest

def merge(intervals: list) -> list:
    if len(intervals) <= 1:
        return intervals
    
    intervals.sort(key = lambda arr: arr[0])
    merged = list()

    currentInterval = intervals[0]

    for interval in intervals:
        if interval[0] <= currentInterval[1]:
            currentInterval[1] = max(interval[1], currentInterval[1])
        else:
            merged.append(currentInterval)
            currentInterval = interval

    merged.append(currentInterval)
    return merged


class TestMergeIntervals(unittest.TestCase):
    
    def test1(self):
        self.assertEqual(merge([]), [])
    
    def test2(self):
        self.assertEqual(merge([[1, 3]]), [[1, 3]])
    
    def test3(self):
        input_intervals = [[1, 2], [3, 4], [5, 6]]
        expected = [[1, 2], [3, 4], [5, 6]]
        self.assertEqual(merge(input_intervals), expected)
    
    def test4(self):
        input_intervals = [[1, 3], [2, 6], [9, 11], [8, 9], [2, 5], [10, 15], [16, 19]]
        expected = [[1, 6], [8, 15], [16, 19]]
        self.assertEqual(merge(input_intervals), expected)
    
    def test5(self):
        input_intervals = [[1, 2], [2, 3], [3, 4]]
        expected = [[1, 4]]
        self.assertEqual(merge(input_intervals), expected)
    
    def test6(self):
        input_intervals = [[1, 10], [2, 5], [3, 7]]
        expected = [[1, 10]]
        self.assertEqual(merge(input_intervals), expected)
    
    def test6(self):
        input_intervals = [[-5, -2], [-3, 0], [1, 4]]
        expected = [[-5, 0], [1, 4]]
        self.assertEqual(merge(input_intervals), expected)
    
    
    def test7(self):
        input_intervals = [[1, 5], [2, 3], [4, 6], [7, 8]]
        expected = [[1, 6], [7, 8]]
        self.assertEqual(merge(input_intervals), expected)


unittest.main()
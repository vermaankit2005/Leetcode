class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
#         sort the intervals based on the start time, compare the end time of the previous interval with the start time of the current interval, if they overlap, remove the interval with the larger end time
        intervals.sort(key=lambda x: x[0])
        count = 0
        prev_end = float('-inf')
        for interval in intervals:
            if interval[0] < prev_end:
                count += 1
                prev_end = min(prev_end, interval[1])
            else:
                prev_end = interval[1]
        return count
        
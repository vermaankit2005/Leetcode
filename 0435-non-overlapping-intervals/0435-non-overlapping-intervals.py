class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: x[0])
        
        count = 0
        previous_end = intervals[0][1]

        for i in range(1, len(intervals)):
            if intervals[i][0] < previous_end:
                count += 1
                current_end = intervals[i][1]
                previous_end = min(previous_end, current_end)
            else:
                previous_end = intervals[i][1]
        
        return count
                
        
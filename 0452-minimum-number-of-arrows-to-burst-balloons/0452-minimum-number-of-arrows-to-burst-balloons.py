class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:

        points.sort(key=lambda x: x[0])

        previous_end = points[0][1]
        count = 1
        
        i = 1
        while i < len(points):
            
            if points[i][0] <= previous_end:
                previous_end = min(previous_end, points[i][1])
                i = i+1
                continue
            
            previous_end = points[i][1]
            count += 1
            i += 1
        
        return count
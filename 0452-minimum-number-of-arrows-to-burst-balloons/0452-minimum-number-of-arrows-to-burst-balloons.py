class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:

        points.sort(key=lambda x: x[0])

        previous_end = float('inf')
        count = 0
        
        i = 0
        while i < len(points):
            count += 1
            previous_end = points[i][1]

            while i < len(points) and points[i][0] <= previous_end:
                previous_end = min(previous_end, points[i][1])
                i += 1
        
        return count 


        
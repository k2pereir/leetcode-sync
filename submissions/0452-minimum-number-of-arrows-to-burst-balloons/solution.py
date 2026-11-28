class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points = sorted(points, key = lambda x: x[1])
        res = len(points)
        prev = float('-inf')
        print(points)
        for start, end in points:
            if start <= prev:
                res -= 1
            else:
                prev = end
        return res
            

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        res = []
        curr = intervals[0]

        for start, end in intervals[1:]:

            if curr[1] < start:
                res.append(curr)
                curr = [start, end]
            else:
                curr[1] = max(end, curr[1])

        
        res.append(curr)
        return res
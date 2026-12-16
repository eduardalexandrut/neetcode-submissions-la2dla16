class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[0])
        removed = 0
        prev_end = intervals[0][1]

        for start, end in intervals[1:]:
            if start >= prev_end: # No overlap, keep this end
                prev_end = end
            else:                 # Overlap, keep the end that finishes first (leaves more space for later)
                prev_end = min(prev_end, end)
                removed += 1
        return removed

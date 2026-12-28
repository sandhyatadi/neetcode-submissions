class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda pair:pair[0])
        output = [intervals[0]]
        for start, end in intervals:
            lastEnd = output[-1][1]
            if start < lastEnd:
                output[-1][1] = min(lastEnd, end)
            else:
                output.append([start, end])
        return (len(intervals)- len(output))
            


        
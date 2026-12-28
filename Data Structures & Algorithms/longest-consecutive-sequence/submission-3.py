class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        res = 0
        for i in nums:
            if i-1 not in numSet:
                len = 1
                while(i+len in numSet):
                    len = len+1
                res = max(res, len)
        return res
        
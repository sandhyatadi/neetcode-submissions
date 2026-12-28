class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count = 0
        nums = set(nums)
        for i in nums:
            if i -1 not in nums:
                length = 1
                while i+length in nums:
                    length = length + 1
                count = max(count, length)
        return count
                
        
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        res = 0 
        for i in nums:
            if i-1 not in num_set:
                len = 1
                while((i+len) in num_set):
                    len = len + 1
                res = max(len, res)
        return res

            
                
        
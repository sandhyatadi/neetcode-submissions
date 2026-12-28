class Solution:
    def jump(self, nums: List[int]) -> int:
        currEnd = 0
        far = 0
        jump = 0
        for i in range(len(nums)-1):
            far = max(far, i + nums[i])
            if i == currEnd:
                jump += 1
                currEnd = far
        return jump

        
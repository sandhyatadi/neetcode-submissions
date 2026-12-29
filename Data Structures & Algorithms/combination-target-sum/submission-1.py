class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()
        def dfs(i, path, total):
            if total == 0:
                res.append(path[:])
            for i in range(i,len(nums)):
                if total < nums[i]:
                    return
                path.append(nums[i])
                dfs(i, path, total-nums[i])
                path.pop()
        dfs(0, [], target)
        return res
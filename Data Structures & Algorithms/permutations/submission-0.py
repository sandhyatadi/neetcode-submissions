class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        def dfs(path):
            if len(path) == len(nums):
                res.append(path.copy())
                return

            for i in nums:
                if i in path: 
                    continue
                path.append(i)
                dfs(path)

                path.pop()
        dfs(path)
        return res
        
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[-1] * (n + 1) for _ in range(n)]

        def dfs(i, prev, dp):
            if i == n:
                return 0
            if dp[i][prev + 1] != -1: return dp[i][prev + 1]
            best = dfs(i + 1, prev, dp)    
            if prev == -1 or nums[i] > nums[prev]:
                best = max(best, 1 + dfs(i + 1, i, dp))
            dp[i][prev + 1] = best
            return dp[i][prev + 1]
        
        return dfs(0, -1, dp)


        
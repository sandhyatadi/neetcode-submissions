class Solution:
    def climbStairs(self, n: int) -> int:
        if n < 2:
            return n
        dp = [0]*(n+1)
        prev2 = 1
        prev = 2
        for i in range(3, n+1):
            curr = prev + prev2
            prev2 = prev
            prev = curr
        return prev
        
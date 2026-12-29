class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(path, openC, closedC):
            if openC == closedC == n:
                res.append(path[:])
                return
            if openC <= n:
                dfs(path + '(', openC + 1, closedC)
            if closedC < openC:
                dfs(path + ')', openC, closedC + 1)
        dfs("", 0, 0)
        return res
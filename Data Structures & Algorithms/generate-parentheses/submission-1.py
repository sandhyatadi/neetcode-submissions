class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(path, openC, closedC):
            if openC == closedC == n:
                res.append(path[:])
                return
            if openC <= n:
                path += '('
                dfs(path, openC+1, closedC)
                path = path[:-1]
            if closedC < openC:
                path += ')'
                dfs(path, openC, closedC+1)
                path = path[:-1]
        dfs("", 0, 0)
        return res
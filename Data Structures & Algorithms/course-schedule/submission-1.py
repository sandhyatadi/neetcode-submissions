class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i: [] for i in range(numCourses)}
        for course, preq in prerequisites:
            preMap[course].append(preq)

        cycle = set()      # courses on the current DFS path
        visited = set()    # courses already fully checked (no cycle through them)

        def dfs(crs):
            if crs in cycle:
                return False        
            if crs in visited:
                return True           # already verified, skip
            cycle.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            cycle.remove(crs)
            visited.add(crs)
            return True

        for c in range(numCourses):
            if not dfs(c):
                return False
        return True

        
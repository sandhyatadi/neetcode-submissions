class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        fresh = 0
        time = 0
        for r in range(ROWS):
            for c in range(COLS):      
                if grid[r][c] == 2:
                    q.append([r,c])
                if grid[r][c] == 1:
                    fresh += 1

        def addCell(r,c):
            nonlocal fresh   
            if (min(r, c) < 0 or r == ROWS or c == COLS or
                grid[r][c] == 0
            ):
                return
            if grid[r][c] == 1:
                grid[r][c] = 2
                q.append([r, c])
                fresh -= 1
        
        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft()
                addCell(r-1, c)
                addCell(r+1, c)
                addCell(r, c-1)
                addCell(r, c+1)
            time += 1

        return time if fresh == 0 else -1
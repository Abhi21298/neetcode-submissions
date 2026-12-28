class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        ROWS, COLS = len(grid), len(grid[0])
        visit  = set()
        q = deque()
        time, fresh = 0, 0

        def rot(r, c):

            if r not in range(ROWS) or c not in range(COLS) or grid[r][c] != 1 or (r,c) in visit:
                return

            visit.add((r,c))
            q.append([r, c])
            nonlocal fresh
            fresh -= 1
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append([r, c])
                    visit.add((r,c))
        

        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = 2
                rot(r - 1, c)
                rot(r + 1, c)
                rot(r, c - 1)
                rot(r, c + 1)
            time += 1
        
        return time if fresh == 0 else -1



class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])

        visited = set()
        ans = []

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        def dfs(r, c):
            nonlocal min_row, min_col, max_row, max_col

            if (r <0 or r>=m or 
                c<0 or c>=n or 
                land[r][c]==0 or 
                (r,c) in visited):
                return 

            # 1. Write your base condition here
            visited.add((r,c))
            if r<min_row:
                min_row=r
            elif r>max_row:
                max_row=r
            if c<min_col:
                min_col=c
            elif c>max_col:
                max_col=c


            # 2. Mark the cell visited


            # 3. Update the four boundaries


            # 4. Explore the four directions
            for dr, dc in directions:
                dfs(r + dr, c + dc)

        for r in range(m):
            for c in range(n):

                if land[r][c] == 1 and (r, c) not in visited:

                    # Initialize boundaries
                    min_row = max_row = r
                    min_col = max_col = c

                    dfs(r, c)

                    ans.append([
                        min_row, min_col,
                        max_row, max_col
                    ])

        return ans

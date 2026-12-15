class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()
        islands = 0
        in_island = False
        island_stack = []
        if len(grid)<1 or len(grid[0])<1:
            return 0
        
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r, c) in seen:
                    continue

                seen.add((r,c))

                if grid[r][c] == "1":
                    island_stack.append((r,c))
                    while island_stack:
                        itm = island_stack.pop(0)
                        ir, ic = itm[0], itm[1]
                        for i,j in zip([-1,0,0,1], [0,-1,1,0]):
                                real_r, real_c = min(max(0, ir+i), len(grid)-1), min(max(0, ic+j), len(grid[0])-1)
                                # print(real_r, real_c,)
                                if (real_r, real_c) not in seen and grid[real_r][real_c] == "1":
                                    island_stack.append((real_r, real_c))
                                    seen.add((real_r, real_c))
                    # print(seen)
                    islands += 1
                    in_island = False
                        
        return islands
                
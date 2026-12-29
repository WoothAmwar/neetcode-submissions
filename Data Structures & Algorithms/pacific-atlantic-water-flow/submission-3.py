class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        r, c = len(heights), len(heights[0])

        ps_coords = []
        as_coords = []
        for i in range(r):
            ps_coords.append((0, i))
            as_coords.append((c-1, i))
        for j in range(c):
            ps_coords.append((j, 0))
            as_coords.append((j, r-1))
        pac = set((cs[1], cs[0]) for cs in ps_coords)
        atl = set((cs[1], cs[0]) for cs in as_coords)

        while len(ps_coords)>0:
            coord = ps_coords.pop(0)
            x, y = coord[0], coord[1]

            for xr, yr in ([(-1,0), (1, 0), (0,1), (0,-1)]):
                ry = min(r-1, max(0, y+yr))
                rx = min(c-1, max(0, x+xr))
                if heights[ry][rx] >= heights[y][x]:
                    if (ry, rx) not in pac:
                        ps_coords.append((rx, ry))
                        pac.add((ry, rx))

        while len(as_coords)>0:
            coord = as_coords.pop(0)
            x, y = coord[0], coord[1]

            for xr, yr in ([(-1,0), (1, 0), (0,1), (0,-1)]):
                ry = min(r-1, max(0, y+yr))
                rx = min(c-1, max(0, x+xr))
                if heights[ry][rx] >= heights[y][x]:
                    if (ry,rx) not in atl:
                        as_coords.append((rx, ry))
                        atl.add((ry, rx))
        both = pac.intersection(atl)
        return list(both)
        


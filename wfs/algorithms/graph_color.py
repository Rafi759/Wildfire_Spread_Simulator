"""Graph coloring: zone classification via multi-source BFS."""
from collections import deque
from config import FIRE,EMBER,TREE,EMPTY,COLS,ROWS,ZONE_NONE,ZONE_SAFE,ZONE_WARN,ZONE_DANGER,DANGER_DIST,WARN_DIST,SAFE_DIST

def compute_zones(grid):
    dist = [[10000]*COLS for _ in range(ROWS)]
    q = deque()
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] in (FIRE,EMBER):
                dist[r][c]=0; q.append((r,c))
    while q:
        r,c=q.popleft()
        for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr,nc=r+dr,c+dc
            if 0<=nr<ROWS and 0<=nc<COLS and dist[nr][nc]==10000:
                dist[nr][nc]=dist[r][c]+1; q.append((nr,nc))
    z=[[ZONE_NONE]*COLS for _ in range(ROWS)]
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] in (TREE,EMPTY):
                d=dist[r][c]
                if d<=DANGER_DIST: z[r][c]=ZONE_DANGER
                elif d<=WARN_DIST: z[r][c]=ZONE_WARN
                elif d>=SAFE_DIST: z[r][c]=ZONE_SAFE
    return z

def zone_stats(zones):
    from config import ZONE_SAFE,ZONE_WARN,ZONE_DANGER,ZONE_NONE
    counts={ZONE_SAFE:0,ZONE_WARN:0,ZONE_DANGER:0,ZONE_NONE:0}
    for row in zones:
        for z in row: counts[z]+=1
    return counts

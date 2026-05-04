"""A* pathfinding for firefighters."""
import heapq
from config import FIRE,EMBER,WATER,ROCK,COLS,ROWS

def heuristic(a, b): return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar_path(grid, start, goal):
    if start==goal: return [start]
    heap = [(heuristic(start,goal), 0, start)]
    came = {start:None}
    g = {start:0}
    while heap:
        _,cost,cur = heapq.heappop(heap)
        if cur==goal:
            path=[]
            while cur: path.append(cur); cur=came[cur]
            return path[::-1]
        if cost > g.get(cur,1e9): continue
        r,c = cur
        for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr,nc = r+dr,c+dc
            if not(0<=nr<ROWS and 0<=nc<COLS): continue
            if grid[nr][nc] in (WATER,ROCK): continue
            mc = 4 if grid[nr][nc] in (FIRE,EMBER) else 1
            ng = cost+mc
            if ng < g.get((nr,nc),1e9):
                g[(nr,nc)]=ng; came[(nr,nc)]=cur
                heapq.heappush(heap,(ng+heuristic((nr,nc),goal),ng,(nr,nc)))
    return []

def nearest_fire(grid, pos):
    from collections import deque
    r0,c0=pos; visited={(r0,c0)}; q=deque([(r0,c0)])
    while q:
        r,c=q.popleft()
        if grid[r][c] in (FIRE,EMBER): return (r,c)
        for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr,nc=r+dr,c+dc
            if 0<=nr<ROWS and 0<=nc<COLS and (nr,nc) not in visited:
                visited.add((nr,nc)); q.append((nr,nc))
    return None


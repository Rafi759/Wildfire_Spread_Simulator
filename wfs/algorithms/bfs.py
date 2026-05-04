"""BFS fire spread with elevation awareness."""
from collections import deque
import random
from config import TREE,FIRE,EMBER,ASH,COLS,ROWS,WIND_DIRS,FIRE_TO_EMBER_PROB,EMBER_TO_ASH_PROB

def _prob(base, ef, et):
    if et > ef:   return min(0.92, base * 1.55)
    elif et < ef: return base * 0.55
    return base

def _nbrs(r, c, wind):
    dirs = [(-1,0),(1,0),(0,-1),(0,1)] + WIND_DIRS.get(wind,[])
    return [(r+dr,c+dc) for dr,dc in dirs if 0<=r+dr<ROWS and 0<=c+dc<COLS]

def bfs_spread(grid, wind="NONE", elevation=None, base_prob=None, wind_prob=None):
    from config import BASE_SPREAD_PROB, WIND_SPREAD_PROB
    bp = base_prob or BASE_SPREAD_PROB
    wp = wind_prob or WIND_SPREAD_PROB
    prob = wp if wind!="NONE" else bp

    q = deque((r,c) for r in range(ROWS) for c in range(COLS) if grid[r][c]==FIRE)
    new_f, ext, nodes = [], [], 0
    for r,c in list(q):
        nodes += 1
        ef = elevation[r][c] if elevation else 0
        for nr,nc in _nbrs(r,c,wind):
            if grid[nr][nc]==TREE:
                et = elevation[nr][nc] if elevation else 0
                if random.random() < _prob(prob,ef,et):
                    new_f.append((nr,nc))
        if random.random() < FIRE_TO_EMBER_PROB: ext.append((r,c))
    for r,c in new_f:
        if grid[r][c]==TREE: grid[r][c]=FIRE
    for r,c in ext:
        if grid[r][c]==FIRE: grid[r][c]=EMBER
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c]==EMBER and random.random()<EMBER_TO_ASH_PROB: grid[r][c]=ASH
    return {"new_fires":new_f,"nodes_visited":nodes}

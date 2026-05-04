"""
Firefighter agent — A* pathfinding, fixed movement logic.
Each step: find nearest fire → compute A* path → move → extinguish.
"""
import random
from config import FIRE,EMBER,ASH,WATER,ROCK,COLS,ROWS,FF_EXT_RADIUS,FF_MOVES
from algorithms.astar import astar_path, nearest_fire

COLOURS = [
    (255,230,50),(60,220,255),(200,80,255),
    (60,255,160),(255,130,50),(255,80,150),
    (80,195,255),(150,255,80),
]
_cidx = 0

class Firefighter:
    def __init__(self, r, c):
        global _cidx
        self.r = r; self.c = c
        self.path = []
        self.target = None
        self.steps_taken = 0
        self.fires_extinguished = 0
        self.colour = COLOURS[_cidx % len(COLOURS)]
        _cidx += 1

    def update(self, grid):
        """Move FF_MOVES steps toward nearest fire, extinguish each step."""
        for _ in range(FF_MOVES):
            self._step(grid)

    def _step(self, grid):
        # Find nearest fire
        t = nearest_fire(grid, (self.r, self.c))
        if t is None:
            self.path = []; return

        # Replan only if target changed or path is empty/stale
        if t != self.target or not self.path or self.path[-1] != t:
            self.target = t
            self.path = astar_path(grid, (self.r, self.c), t)

        # Move one step
        if len(self.path) > 1:
            nr, nc = self.path[1]
            if grid[nr][nc] not in (WATER, ROCK):
                self.r, self.c = nr, nc
                self.path.pop(0)
                self.steps_taken += 1
        elif len(self.path) == 1:
            # Already at target — clear path
            self.path = []

        # Extinguish in radius
        for dr in range(-FF_EXT_RADIUS, FF_EXT_RADIUS+1):
            for dc in range(-FF_EXT_RADIUS, FF_EXT_RADIUS+1):
                nr, nc = self.r+dr, self.c+dc
                if 0<=nr<ROWS and 0<=nc<COLS:
                    if grid[nr][nc] in (FIRE, EMBER):
                        grid[nr][nc] = ASH
                        self.fires_extinguished += 1

"""Procedural forest map with terrain elevation."""
import random
from config import EMPTY,TREE,FIRE,WATER,ROCK,ASH,COLS,ROWS,ELEV_FLAT,ELEV_HILL,ELEV_PEAK

class Grid:
    def __init__(self):
        self.cols,self.rows = COLS,ROWS
        self.cells=[]; self.elevation=[]
        self.generate()

    def generate(self):
        random.seed()
        g=[]
        for r in range(self.rows):
            row=[]
            for c in range(self.cols):
                x=random.random()
                if x<0.03: row.append(EMPTY)
                elif x<0.05: row.append(ROCK)
                else: row.append(TREE)
            g.append(row)
        # River
        rv=int(self.rows*0.62)
        for c in range(self.cols):
            g[rv][c]=WATER
            if c%4!=0 and rv+1<self.rows: g[rv+1][c]=WATER
        # Lake
        lr,lc=int(self.rows*0.15),int(self.cols*0.12)
        for dr in range(-2,3):
            for dc in range(-3,4):
                nr,nc=lr+dr,lc+dc
                if 0<=nr<self.rows and 0<=nc<self.cols: g[nr][nc]=WATER
        # Rock ridge
        rc=int(self.cols*0.55)
        for r in range(int(self.rows*0.1),int(self.rows*0.45)):
            if rc<self.cols: g[r][rc]=ROCK
            if rc+1<self.cols: g[r][rc+1]=ROCK
        # Firebreak
        br=int(self.rows*0.35)
        for c in range(int(self.cols*0.25),int(self.cols*0.75)):
            if g[br][c]==TREE: g[br][c]=EMPTY
        self.cells=g
        # Elevation
        elev=[[ELEV_FLAT]*self.cols for _ in range(self.rows)]
        for hcr,hcc in [(int(self.rows*0.2),int(self.cols*0.75)),(int(self.rows*0.75),int(self.cols*0.2))]:
            for r in range(self.rows):
                for c in range(self.cols):
                    d=abs(r-hcr)+abs(c-hcc)
                    if d<=3 and elev[r][c]==ELEV_FLAT: elev[r][c]=ELEV_PEAK
                    elif d<=7 and elev[r][c]==ELEV_FLAT: elev[r][c]=ELEV_HILL
        self.elevation=elev

    def in_bounds(self,r,c): return 0<=r<self.rows and 0<=c<self.cols

    def ignite(self,r,c):
        if not self.in_bounds(r,c): return False
        if self.cells[r][c] not in (TREE,EMPTY): return False
        self.cells[r][c]=FIRE
        for dr in range(-1,2):
            for dc in range(-1,2):
                nr,nc=r+dr,c+dc
                if self.in_bounds(nr,nc) and self.cells[nr][nc]==TREE:
                    if random.random()<0.5: self.cells[nr][nc]=FIRE
        return True

    def stats(self):
        t=b=e=a=w=rk=em=0
        for row in self.cells:
            for cell in row:
                if cell==TREE: t+=1
                elif cell==FIRE: b+=1
                elif cell==3: e+=1
                elif cell==ASH: a+=1
                elif cell==WATER: w+=1
                elif cell==ROCK: rk+=1
                else: em+=1
        return dict(trees=t,burning=b,ember=e,ash=a,water=w,rock=rk,empty=em)

    def has_fire(self):
        return any(FIRE in row or 3 in row for row in self.cells)

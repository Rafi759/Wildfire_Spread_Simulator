"""Main game loop — optimized, bug-free."""
import time, random, math, pygame
from config import *
from simulation.grid import Grid
from simulation.firefighter import Firefighter
from algorithms.bfs import bfs_spread
from algorithms.dfs import dfs_spread
from algorithms.graph_color import compute_zones, zone_stats
from ui.renderer import Renderer
from ui.sidebar import Sidebar

class Game:
    def __init__(self, settings=None):
        self.screen=pygame.display.set_mode((SCREEN_W,SCREEN_H),pygame.RESIZABLE)
        pygame.display.set_caption("Wildfire Spread Simulator — CSE316")
        icon=pygame.Surface((32,32)); icon.fill((20,20,15))
        pygame.draw.circle(icon,(255,80,0),(16,16),12)
        pygame.draw.circle(icon,(255,200,0),(16,16),6)
        pygame.display.set_icon(icon)
        self.clock=pygame.time.Clock()

        s=settings or {}
        self.algo=s.get("algo","BFS"); self.wind=s.get("wind","EAST")
        self.speed=s.get("speed",DEFAULT_SPEED)
        import config as cfg
        cfg.BASE_SPREAD_PROB=s.get("spread",BASE_SPREAD_PROB)
        cfg.WIND_SPREAD_PROB=s.get("wind_spread",WIND_SPREAD_PROB)

        self.grid=Grid(); self.ffs=[]
        self.zones=compute_zones(self.grid.cells)
        self.renderer=Renderer(self.screen)
        self.sidebar=Sidebar(self.screen)

        self.running=False; self.step=0; self.nodes=0
        self.start_t=None; self.elapsed=0.0
        self._last=0.0; self._last_auto=0
        self._sr=None; self._night=0.0

    def run(self):
        while True:
            self._events(); self._tick(); self._dn(); self._draw()
            self.clock.tick(FPS)

    def _events(self):
        for e in pygame.event.get():
            if e.type==pygame.QUIT: pygame.quit();import sys;sys.exit()
            elif e.type==pygame.VIDEORESIZE:
                self.screen=pygame.display.set_mode((e.w,e.h),pygame.RESIZABLE)
                self.renderer=Renderer(self.screen)
                self.sidebar=Sidebar(self.screen)
            elif e.type==pygame.KEYDOWN: self._key(e.key)
            elif e.type==pygame.MOUSEBUTTONDOWN:
                mx,my=e.pos
                if mx<COLS*CELL:
                    c,r=mx//CELL,my//CELL
                    if e.button==1:
                        if self.grid.ignite(r,c):
                            self.zones=compute_zones(self.grid.cells)
                    elif e.button==3:
                        if self.grid.in_bounds(r,c) and self.grid.cells[r][c]==TREE:
                            self.grid.cells[r][c]=EMPTY

    def _key(self,k):
        if k==pygame.K_SPACE:
            self.running=not self.running
            if self.running:
                if not self.start_t: self.start_t=time.time()
                if not self._sr: self._sr=time.time()
        elif k==pygame.K_r: self._reset()
        elif k==pygame.K_f: self._add_ff()
        elif k==pygame.K_1: self.algo="BFS"
        elif k==pygame.K_2: self.algo="DFS"
        elif k==pygame.K_w: self.wind="NORTH"
        elif k==pygame.K_s: self.wind="SOUTH"
        elif k==pygame.K_d: self.wind="EAST"
        elif k==pygame.K_a: self.wind="WEST"
        elif k==pygame.K_n: self.wind="NONE"
        elif k in(pygame.K_PLUS,pygame.K_EQUALS,pygame.K_KP_PLUS):
            self.speed=min(15,self.speed+1)
        elif k in(pygame.K_MINUS,pygame.K_KP_MINUS):
            self.speed=max(1,self.speed-1)
        elif k==pygame.K_ESCAPE: pygame.quit();import sys;sys.exit()

    def _dn(self):
        if not self._sr: self._night=0.0; return
        e=time.time()-self._sr
        ph=(e%DAY_DUR)/DAY_DUR
        nf=max(0.0,math.sin(ph*math.pi*2-math.pi/2)*-0.5+0.5)
        self._night=nf*NIGHT_ALPHA

    def _tick(self):
        if not self.running: return
        now=time.time()
        if now-self._last<1.0/self.speed: return
        self._last=now
        from config import BASE_SPREAD_PROB,WIND_SPREAD_PROB
        fn=bfs_spread if self.algo=="BFS" else dfs_spread
        res=fn(self.grid.cells,wind=self.wind,elevation=self.grid.elevation,
               base_prob=BASE_SPREAD_PROB,wind_prob=WIND_SPREAD_PROB)
        self.nodes+=res["nodes_visited"]; self.step+=1
        self.elapsed=time.time()-(self.start_t or time.time())
        for ff in self.ffs: ff.update(self.grid.cells)
        # Auto dispatch
        st=self.grid.stats(); b=st["burning"]+st["ember"]
        if b>8 and len(self.ffs)<8 and self.step-self._last_auto>=12:
            self._add_ff(); self._last_auto=self.step
        if self.step%3==0: self.zones=compute_zones(self.grid.cells)
        if not self.grid.has_fire(): self.running=False

    def _add_ff(self):
        if len(self.ffs)>=8: return
        fc=[(r,c) for r in range(ROWS) for c in range(COLS) if self.grid.cells[r][c] in(FIRE,EMBER)]
        if fc:
            tr,tc=random.choice(fc)
            for _ in range(30):
                dr,dc=random.randint(-12,12),random.randint(-12,12)
                nr,nc=max(0,min(ROWS-1,tr+dr)),max(0,min(COLS-1,tc+dc))
                if self.grid.cells[nr][nc] in(TREE,EMPTY) and abs(dr)+abs(dc)>4:
                    self.ffs.append(Firefighter(nr,nc)); return
            self.ffs.append(Firefighter(max(0,min(ROWS-1,tr+random.randint(-8,8))),
                                         max(0,min(COLS-1,tc+random.randint(-8,8)))))
        else:
            self.ffs.append(Firefighter(random.randint(0,ROWS-1),random.randint(0,COLS-1)))

    def _reset(self):
        self.grid=Grid(); self.ffs=[]
        self.zones=compute_zones(self.grid.cells)
        self.running=False; self.step=0; self.nodes=0
        self.start_t=None; self.elapsed=0.0
        self._last_auto=0; self._sr=None; self._night=0.0

    def _tl(self):
        if not self._sr: return "DAY"
        e=time.time()-self._sr; ph=(e%DAY_DUR)/DAY_DUR
        if self._night>80: return "NIGHT"
        elif self._night>30: return "DUSK" if ph<0.5 else "DAWN"
        return "DAY"

    def _draw(self):
        self.screen.fill(UI_BG)
        self.renderer.draw_grid(self.grid.cells,self.zones,self.grid.elevation)
        self.renderer.draw_day_night(self._night)
        self.renderer.draw_firefighters(self.ffs)
        st=self.grid.stats(); zc=zone_stats(self.zones)
        ff_ext=sum(f.fires_extinguished for f in self.ffs)
        self.sidebar.draw(algo=self.algo,wind=self.wind,speed=self.speed,
            running=self.running,step=self.step,nodes=self.nodes,elapsed=self.elapsed,
            stats=st,zone_counts=zc,num_ff=len(self.ffs),
            ff_extinguished=ff_ext,time_label=self._tl())
        pygame.display.flip()

"""Grid renderer with elevation shading and day/night overlay."""
import random, pygame
from config import (COLS,ROWS,CELL,EMPTY,TREE,FIRE,EMBER,ASH,WATER,ROCK,
                    ZONE_SAFE,ZONE_WARN,ZONE_DANGER,COL,ZONE_OVERLAY,
                    ELEV_FLAT,ELEV_HILL,ELEV_PEAK)

TREE_SHADES=[(25,85,25),(30,95,30),(22,78,22),(35,100,30),(20,82,35),(28,92,28)]
_tmap={}

class Renderer:
    def __init__(self, screen):
        self.screen=screen
        self._ff_font=None

    def _ff_f(self):
        if not self._ff_font:
            self._ff_font=pygame.font.SysFont("segoeui",10,bold=True)
        return self._ff_font

    def draw_grid(self, cells, zones, elevation=None):
        for r in range(ROWS):
            for c in range(COLS):
                self._cell(r,c,cells[r][c],zones[r][c],
                           elevation[r][c] if elevation else ELEV_FLAT)

    def _cell(self, r, c, state, zone, elev):
        x,y=c*CELL,r*CELL
        rect=pygame.Rect(x,y,CELL,CELL)
        if state==TREE:
            k=(r,c)
            if k not in _tmap:
                shade=list(random.choice(TREE_SHADES))
                if elev==ELEV_HILL: shade=[min(255,v+8) for v in shade]
                elif elev==ELEV_PEAK: shade=[min(255,v+18) for v in shade]
                _tmap[k]=tuple(shade)
            col=_tmap[k]
        elif state==ROCK and elev==ELEV_PEAK:
            col=(115,95,72)
        else:
            col=COL.get(state,(15,15,15))
        pygame.draw.rect(self.screen,col,rect)
        # Elevation outline
        if elev==ELEV_PEAK and state in (TREE,ROCK,EMPTY):
            pygame.draw.rect(self.screen,(55,68,50),rect,1)
        elif elev==ELEV_HILL and state in (TREE,EMPTY):
            pygame.draw.rect(self.screen,(38,52,35),rect,1)
        # Fire flicker
        if state==FIRE:
            f=random.random()
            if f>0.55:
                inner=pygame.Rect(x+3,y+3,CELL-6,CELL-6)
                pygame.draw.rect(self.screen,(255,230,20) if f>0.85 else (255,120,20),inner)
            if f>0.92:
                pygame.draw.rect(self.screen,(255,255,200),pygame.Rect(x+5,y+5,CELL-10,CELL-10))
        elif state==EMBER:
            pygame.draw.rect(self.screen,(185,65,0),pygame.Rect(x+3,y+3,CELL-6,CELL-6))
            if random.random()>0.7:
                pygame.draw.rect(self.screen,(255,135,0),pygame.Rect(x+5,y+5,CELL-10,CELL-10))
        elif state==WATER and random.random()>0.88:
            pygame.draw.rect(self.screen,(75,155,215),pygame.Rect(x+3,y+4,CELL-6,2))
        # Zone overlay
        if zone in ZONE_OVERLAY:
            rv,gv,bv,alpha=ZONE_OVERLAY[zone]
            ov=pygame.Surface((CELL,CELL),pygame.SRCALPHA)
            ov.fill((rv,gv,bv,alpha))
            self.screen.blit(ov,(x,y))

    def draw_day_night(self, alpha):
        if alpha<=0: return
        ov=pygame.Surface((COLS*CELL,ROWS*CELL),pygame.SRCALPHA)
        ov.fill((8,8,35,int(alpha)))
        self.screen.blit(ov,(0,0))

    def draw_firefighters(self, ffs):
        f=self._ff_f()
        for ff in ffs:
            cx=ff.c*CELL+CELL//2; cy=ff.r*CELL+CELL//2
            pygame.draw.circle(self.screen,(0,0,0),(cx,cy),8)
            pygame.draw.circle(self.screen,ff.colour,(cx,cy),7)
            pygame.draw.circle(self.screen,(255,255,255),(cx,cy),7,1)
            lb=f.render("F",True,(0,0,0))
            self.screen.blit(lb,(cx-lb.get_width()//2,cy-lb.get_height()//2))

"""Start menu — clean professional dark design."""
import math, random, pygame
from config import SCREEN_W,SCREEN_H,SB_GREEN,SB_RED,SB_AMBER,SB_BLUE,SB_CYAN,SB_PURPLE,SB_ORANGE,SB_TEXT,SB_MUTED,SB_WHITE,SB_BG

class MenuScreen:
    def __init__(self,screen):
        self.screen=screen; self.tick=0
        pygame.font.init()
        self.fBig =pygame.font.SysFont("segoeui",54,bold=True)
        self.fMed =pygame.font.SysFont("segoeui",20,bold=True)
        self.fSm  =pygame.font.SysFont("segoeui",15)
        self.fXs  =pygame.font.SysFont("segoeui",13)
        self.fKey =pygame.font.SysFont("consolas",12,bold=True)
        self.parts=[{'x':float(random.randint(0,SCREEN_W)),'y':float(random.randint(SCREEN_H-120,SCREEN_H)),
                     'vx':random.uniform(-0.4,0.4),'vy':random.uniform(-1.5,-0.4),
                     'life':random.randint(10,60),'ml':random.randint(30,60),'s':random.randint(2,5)}
                    for _ in range(70)]
        self.algo="BFS"; self.wind="EAST"; self.diff="NORMAL"
        self.clock=pygame.time.Clock()

    def run(self):
        while True:
            self.clock.tick(60); self.tick+=1
            for e in pygame.event.get():
                if e.type==pygame.QUIT: pygame.quit(); import sys;sys.exit()
                elif e.type==pygame.KEYDOWN:
                    k=e.key
                    if k in(pygame.K_RETURN,pygame.K_SPACE): return self._cfg()
                    elif k==pygame.K_ESCAPE: pygame.quit();import sys;sys.exit()
                    elif k==pygame.K_1: self.algo="BFS"
                    elif k==pygame.K_2: self.algo="DFS"
                    elif k==pygame.K_e: self.diff="EASY"
                    elif k==pygame.K_n: self.diff="NORMAL"
                    elif k==pygame.K_h: self.diff="HARD"
                    elif k==pygame.K_w: self.wind="NORTH"
                    elif k==pygame.K_s: self.wind="SOUTH"
                    elif k==pygame.K_d: self.wind="EAST"
                    elif k==pygame.K_a: self.wind="WEST"
                    elif k==pygame.K_0: self.wind="NONE"
                elif e.type==pygame.MOUSEBUTTONDOWN and e.button==1:
                    self._click(e.pos)
            self._draw(); pygame.display.flip()

    def _cfg(self):
        dm={"EASY":(0.12,0.20,2),"NORMAL":(0.18,0.28,3),"HARD":(0.28,0.42,5)}
        sp,ws,spd=dm[self.diff]
        return{"algo":self.algo,"wind":self.wind,"spread":sp,"wind_spread":ws,"speed":spd}

    def _click(self,pos):
        mx,my=pos; cx=SCREEN_W//2
        if 330<=my<=360:
            if cx-150<=mx<=cx-20: self.algo="BFS"
            elif cx+20<=mx<=cx+150: self.algo="DFS"
        if 390<=my<=420:
            if cx-170<=mx<=cx-60: self.diff="EASY"
            elif cx-50<=mx<=cx+50: self.diff="NORMAL"
            elif cx+60<=mx<=cx+170: self.diff="HARD"
        if 450<=my<=480:
            opts=["NONE","NORTH","SOUTH","EAST","WEST"]
            sw=len(opts)*94; sx=cx-sw//2
            for i,w in enumerate(opts):
                bx=sx+i*94
                if bx<=mx<=bx+86: self.wind=w

    def _draw(self):
        self.screen.fill((10,14,12))
        cx,cy=SCREEN_W//2,SCREEN_H//2
        # Grid bg
        for x in range(0,SCREEN_W,42):
            pygame.draw.line(self.screen,(20,28,22),(x,0),(x,SCREEN_H),1)
        for y in range(0,SCREEN_H,42):
            pygame.draw.line(self.screen,(20,28,22),(0,y),(SCREEN_W,y),1)
        # Particles
        for p in self.parts:
            r=max(0.0,min(1.0,p['life']/max(1,p['ml'])))
            col=(255,int(110*r),0)
            px,py=int(p['x']),int(p['y'])
            if 0<=px<SCREEN_W and 0<=py<SCREEN_H:
                pygame.draw.circle(self.screen,col,(px,py),max(1,p['s']))
            p['x']+=p['vx']; p['y']+=p['vy']; p['life']-=1
            if p['life']<=0:
                p['x']=float(random.randint(0,SCREEN_W))
                p['y']=float(SCREEN_H+5)
                p['life']=p['ml']; p['vy']=random.uniform(-1.5,-0.4)

        # Title
        pulse=abs(math.sin(self.tick*0.025))*18
        gc=(max(0,min(255,45+int(pulse))),max(0,min(255,200+int(pulse*0.5))),max(0,min(255,75+int(pulse*0.3))))
        t1=self.fBig.render("WILDFIRE",True,gc)
        t2=self.fBig.render("SIMULATOR",True,(210,55,28))
        self.screen.blit(t1,(cx-t1.get_width()//2,38))
        self.screen.blit(t2,(cx-t2.get_width()//2,96))
        sub=self.fXs.render("CSE316  ·  Artificial Intelligence Lab  ·  BFS  ·  DFS  ·  A*  ·  Graph Coloring",True,(60,90,65))
        self.screen.blit(sub,(cx-sub.get_width()//2,162))

        # Divider
        pygame.draw.line(self.screen,(35,58,38),(cx-300,182),(cx+300,182),1)

        # Feature pills
        feats=[("BFS / DFS",SB_BLUE),("A* Pathfinding",SB_PURPLE),
               ("Graph Coloring",SB_GREEN),("Day/Night",SB_AMBER),("Terrain Elev.",SB_CYAN)]
        tw=sum(self.fXs.render(f[0],True,(0,0,0)).get_width()+20 for f in feats)+40
        fx=cx-tw//2
        for txt,col in feats:
            ts=self.fXs.render(txt,True,col)
            bw=ts.get_width()+18; bh=20
            br=pygame.Rect(fx,192,bw,bh)
            pygame.draw.rect(self.screen,(18,26,20),br,border_radius=10)
            pygame.draw.rect(self.screen,col,br,1,border_radius=10)
            self.screen.blit(ts,(fx+9,192+(bh-ts.get_height())//2))
            fx+=bw+8

        pygame.draw.line(self.screen,(35,58,38),(cx-300,224),(cx+300,224),1)

        # Settings panel
        panel=pygame.Rect(cx-310,232,620,270)
        pygame.draw.rect(self.screen,(16,22,18),panel,border_radius=12)
        pygame.draw.rect(self.screen,(38,62,42),panel,1,border_radius=12)

        self._glabel("ALGORITHM",cx,248)
        self._btn("1  BFS", cx-150,268,120,28,self.algo=="BFS", SB_BLUE)
        self._btn("2  DFS", cx+  20,268,120,28,self.algo=="DFS", SB_ORANGE)

        self._glabel("DIFFICULTY",cx,310)
        self._btn("E  EASY",  cx-170,330,100,28,self.diff=="EASY",  SB_GREEN)
        self._btn("N  NORMAL",cx- 55,330,100,28,self.diff=="NORMAL",SB_AMBER)
        self._btn("H  HARD",  cx+ 60,330,100,28,self.diff=="HARD",  SB_RED)

        self._glabel("WIND DIRECTION",cx,372)
        wopts=[("0 NONE","NONE"),("W NORTH","NORTH"),("S SOUTH","SOUTH"),
               ("D EAST","EAST"),("A WEST","WEST")]
        tw2=len(wopts)*92; wx=cx-tw2//2
        for lbl,wv in wopts:
            self._btn(lbl,wx,392,84,28,self.wind==wv,SB_CYAN); wx+=92

        pygame.draw.line(self.screen,(38,62,42),(cx-305,432),(cx+305,432),1)

        # Hint row
        hints=[("1/2","Algo"),("E/N/H","Diff"),("WASD/0","Wind"),("ENTER","Start"),("ESC","Quit")]
        hx=cx-260
        for k,v in hints:
            ks=self.fXs.render(k,True,(170,175,60))
            vs=self.fXs.render(f":{v} ",True,(80,95,80))
            self.screen.blit(ks,(hx,438)); hx+=ks.get_width()
            self.screen.blit(vs,(hx,438)); hx+=vs.get_width()+6

        # Start button
        p2=abs(math.sin(self.tick*0.05))
        sg=(int(35+p2*25),int(155+p2*55),int(35+p2*25))
        sr=pygame.Rect(cx-145,SCREEN_H-105,290,52)
        pygame.draw.rect(self.screen,sg,sr,border_radius=10)
        pygame.draw.rect(self.screen,SB_GREEN,sr,2,border_radius=10)
        st=self.fMed.render("PRESS ENTER TO START",True,(12,20,12))
        self.screen.blit(st,(cx-st.get_width()//2,SCREEN_H-88))

        pygame.draw.line(self.screen,(30,50,32),(0,SCREEN_H-38),(SCREEN_W,SCREEN_H-38),1)
        vt=self.fXs.render("v5.0  ·  Green University of Bangladesh  ·  CSE316 AI Lab",True,(45,65,48))
        self.screen.blit(vt,(cx-vt.get_width()//2,SCREEN_H-28))

    def _glabel(self,t,cx,y):
        s=self.fXs.render(t,True,(70,100,72))
        self.screen.blit(s,(cx-s.get_width()//2,y))

    def _btn(self,t,x,y,w,h,sel,col):
        r=pygame.Rect(x,y,w,h)
        if sel:
            pygame.draw.rect(self.screen,col,r,border_radius=6)
            s=self.fXs.render(t,True,(12,16,12))
        else:
            pygame.draw.rect(self.screen,(22,30,24),r,border_radius=6)
            pygame.draw.rect(self.screen,col,r,1,border_radius=6)
            s=self.fXs.render(t,True,col)
        self.screen.blit(s,(x+w//2-s.get_width()//2,y+h//2-s.get_height()//2))

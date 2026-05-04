"""
Sidebar — matches screenshot: dark bg, colored section headers,
icon rows, 2-column controls grid.
"""
import pygame
from config import (COLS,ROWS,CELL,SIDEBAR_W,SCREEN_H,
                    ZONE_SAFE,ZONE_WARN,ZONE_DANGER,
                    SB_BG,SB_TITLE,SB_BORDER,
                    SB_S_STATUS,SB_S_SIM,SB_S_FIRE,SB_S_ZONE,SB_S_FF,SB_S_CTRL,
                    SB_C_STATUS,SB_C_SIM,SB_C_FIRE,SB_C_ZONE,SB_C_FF,SB_C_CTRL,
                    SB_TEXT,SB_MUTED,SB_WHITE,
                    SB_GREEN,SB_RED,SB_AMBER,SB_BLUE,SB_PURPLE,SB_CYAN,SB_ORANGE,
                    BADGE_BG,BADGE_BD)

_READY=False
class Sidebar:
    FT=FH=FB=FS=FM=FX=None

    def __init__(self,screen):
        self.screen=screen
        self.x=COLS*CELL+1
        self.w=SIDEBAR_W-2
        self.h=SCREEN_H
        self._init_fonts()
        self._L=self._layout()

    @classmethod
    def _init_fonts(cls):
        global _READY
        if _READY: return
        pygame.font.init()
        cls.FT=pygame.font.SysFont("segoeui",14,bold=True)
        cls.FH=pygame.font.SysFont("segoeui",13,bold=True)
        cls.FB=pygame.font.SysFont("segoeui",13)
        cls.FS=pygame.font.SysFont("segoeui",12)
        cls.FM=pygame.font.SysFont("consolas",12,bold=True)
        cls.FX=pygame.font.SysFont("segoeui",11)
        _READY=True

    def _layout(self):
        h=self.h
        return {
            "banner"  :(0,           int(h*0.075)),
            "status"  :(int(h*0.075),int(h*0.215)),
            "sim"     :(int(h*0.215),int(h*0.330)),
            "fire"    :(int(h*0.330),int(h*0.530)),
            "zone"    :(int(h*0.530),int(h*0.640)),
            "ff"      :(int(h*0.640),int(h*0.730)),
            "controls":(int(h*0.730),h),
        }

    def draw(self,*,algo,wind,speed,running,step,nodes,elapsed,
             stats,zone_counts,num_ff,ff_extinguished,time_label="DAY"):
        # Full sidebar bg
        pygame.draw.rect(self.screen,SB_BG,pygame.Rect(self.x,0,self.w,self.h))
        # Left edge separator
        pygame.draw.line(self.screen,(60,75,90),(self.x,0),(self.x,self.h),2)

        L=self._L
        self._banner  (L["banner"],   time_label)
        self._status  (L["status"],   algo,wind,speed,running)
        self._sim     (L["sim"],      step,nodes,elapsed)
        self._fire    (L["fire"],     stats)
        self._zones   (L["zone"],     zone_counts)
        self._ff      (L["ff"],       num_ff,ff_extinguished)
        self._controls(L["controls"])

    # ── BANNER ─────────────────────────────────────────────────────────────────
    def _banner(self,span,time_label):
        y0,y1=span
        pygame.draw.rect(self.screen,SB_TITLE,pygame.Rect(self.x,y0,self.w,y1-y0))
        pygame.draw.line(self.screen,(60,80,100),(self.x,y1-1),(self.x+self.w,y1-1),1)

        # Fire icon area
        fx=self.x+self.w-32
        pygame.draw.circle(self.screen,(180,60,20),(fx+12,y0+(y1-y0)//2),12)
        fi=self.FH.render("🔥",True,(255,180,50))
        self.screen.blit(fi,(fx+2,y0+(y1-y0)//2-fi.get_height()//2))

        t1=self.FT.render("WILDFIRE SIMULATOR",True,(220,230,240))
        t2=self.FX.render("CSE316  ·  AI Lab Project",True,(120,140,160))
        mid=y0+(y1-y0)//2
        self.screen.blit(t1,(self.x+12,mid-t1.get_height()-1))
        self.screen.blit(t2,(self.x+12,mid+2))

    # ── STATUS ──────────────────────────────────────────────────────────────────
    def _status(self,span,algo,wind,speed,running):
        y0,y1=span
        self._sec(y0,"STATUS",SB_S_STATUS,SB_C_STATUS)
        y=y0+24; dy=max(1,(y1-y)//4)
        # Running badge
        if running:
            self._badge_row(y,"⚙","Algorithm",algo,SB_C_STATUS,
                            SB_GREEN,bold_val=True)
        else:
            pb_rect=pygame.Rect(self.x+self.w-72,y+1,68,18)
            pygame.draw.rect(self.screen,SB_AMBER,pb_rect,border_radius=4)
            ps=self.FX.render("PAUSED",True,(30,25,10))
            self.screen.blit(ps,(pb_rect.x+(68-ps.get_width())//2,y+1+(18-ps.get_height())//2))
            self.screen.blit(self.FB.render("⚙  Algorithm",True,SB_MUTED),(self.x+12,y))
        y+=dy
        ac=SB_BLUE if algo=="BFS" else SB_ORANGE
        self._badge_row(y,"⚙","Algorithm",algo,SB_MUTED,ac,bold_val=True)
        y+=dy
        icons={"NONE":"○","NORTH":"↑","SOUTH":"↓","EAST":"→","WEST":"←"}
        self._badge_row(y,"⇄","Wind",f"{icons.get(wind,'○')} {wind.capitalize()}",SB_MUTED,SB_CYAN)
        y+=dy
        self._badge_row(y,"⚡","Speed",f"{speed} steps/s",SB_MUTED,SB_TEXT)

    # ── SIMULATION ──────────────────────────────────────────────────────────────
    def _sim(self,span,step,nodes,elapsed):
        y0,y1=span
        self._sec(y0,"SIMULATION",SB_S_SIM,SB_C_SIM)
        y=y0+24; dy=max(1,(y1-y)//3)
        self._badge_row(y,"⏱","Steps",      f"{step:,}",   SB_MUTED,SB_BLUE)
        self._badge_row(y+dy,"◎","Nodes visited",f"{nodes:,}",SB_MUTED,SB_BLUE)
        self._badge_row(y+dy*2,"⌛","Elapsed",f"{elapsed:.1f}s",SB_MUTED,SB_TEXT)

    # ── FIRE STATUS ─────────────────────────────────────────────────────────────
    def _fire(self,span,stats):
        y0,y1=span
        self._sec(y0,"FIRE STATUS",SB_S_FIRE,SB_C_FIRE)
        y=y0+24
        total=max(1,stats["trees"]+stats["ash"]+stats["burning"]+stats["ember"])
        pct=round(stats["ash"]/total*100,1)
        dy=max(1,(y1-y-16)//5)
        self._badge_row(y,   "🌲","Trees alive",  f"{stats['trees']:,}",  SB_MUTED,SB_GREEN,bv=True)
        self._badge_row(y+dy,"🔥","Burning",       f"{stats['burning']:,}",SB_MUTED,
                        SB_RED if stats['burning']>0 else SB_MUTED, bv=stats['burning']>0)
        self._badge_row(y+dy*2,"✦","Embers",f"{stats['ember']:,}",SB_MUTED,
                        SB_AMBER if stats['ember']>0 else SB_MUTED)
        self._badge_row(y+dy*3,"☁","Burned (ash)",f"{stats['ash']:,}",SB_MUTED,SB_MUTED)
        vc=SB_RED if pct>50 else (SB_AMBER if pct>20 else SB_GREEN)
        self._badge_row(y+dy*4,"◈","% Destroyed",f"{pct}%",SB_MUTED,vc,bv=True)
        self._pbar(pct/100,y1-14)

    # ── ZONE MAP ────────────────────────────────────────────────────────────────
    def _zones(self,span,zc):
        y0,y1=span
        self._sec(y0,"ZONE MAP  (Graph Coloring)",SB_S_ZONE,SB_C_ZONE)
        y=y0+24; dy=(y1-y)//3
        self._zone_row(y,      "●","DANGER",zc.get(ZONE_DANGER,0),SB_RED,  (80,25,20))
        self._zone_row(y+dy,   "●","WARN",  zc.get(ZONE_WARN,  0),SB_AMBER,(80,60,15))
        self._zone_row(y+dy*2, "●","SAFE",  zc.get(ZONE_SAFE,  0),SB_GREEN,(20,65,30))

    # ── FIREFIGHTERS ────────────────────────────────────────────────────────────
    def _ff(self,span,num_ff,ff_ext):
        y0,y1=span
        self._sec(y0,"FIREFIGHTERS  (A* Pathfinding)",SB_S_FF,SB_C_FF)
        y=y0+24; dy=max(1,(y1-y)//2)
        self._badge_row(y,   "🚒","Active agents",    str(num_ff), SB_MUTED,SB_PURPLE,bv=True)
        self._badge_row(y+dy,"💧","Cells extinguished",f"{ff_ext:,}",SB_MUTED,SB_CYAN)

    # ── CONTROLS ────────────────────────────────────────────────────────────────
    def _controls(self,span):
        y0,y1=span
        self._sec(y0,"CONTROLS",SB_S_CTRL,SB_C_CTRL)
        y=y0+24; avail=y1-y
        # 2-column grid layout like screenshot
        ctrls=[
            ("Click",  "🔥 Ignite fire",  "RClick","🌲 Clear tree"),
            ("SPACE",  "▶ Start/Pause",   "F",     "🚒 Add firefighter"),
            ("R",      "↺ Reset map",     "WASD",  "⇄ Wind dir"),
            ("1/2",    "⚙ BFS / DFS",    "N/N",   "○ No wind"),
            ("+/-",    "⚡ Speed",        "ESC",   "✕ Quit"),
        ]
        n=len(ctrls)
        row_h=max(1,avail//(n+1))
        half=self.w//2-6
        for i,(k1,d1,k2,d2) in enumerate(ctrls):
            ry=y+i*row_h
            if ry+row_h>y1: break
            # Left cell
            self._ctrl_cell(self.x+4, ry, half, row_h-2, k1, d1)
            # Right cell
            self._ctrl_cell(self.x+half+8, ry, half, row_h-2, k2, d2)

    # ── PRIMITIVES ──────────────────────────────────────────────────────────────
    def _sec(self,y,text,bg,accent):
        h=22
        pygame.draw.rect(self.screen,bg,pygame.Rect(self.x,y,self.w,h))
        pygame.draw.rect(self.screen,accent,pygame.Rect(self.x,y,4,h))
        pygame.draw.line(self.screen,SB_BORDER,(self.x,y+h),(self.x+self.w,y+h),1)
        s=self.FH.render(text,True,accent)
        self.screen.blit(s,(self.x+12,y+(h-s.get_height())//2))

    def _badge_row(self,y,icon,key,val,kc,vc,bv=False,bold_val=False):
        # Icon
        ic=self.FS.render(icon,True,kc)
        self.screen.blit(ic,(self.x+8,y))
        # Key
        ks=self.FB.render(key,True,kc)
        self.screen.blit(ks,(self.x+22,y))
        # Value right-aligned
        vf=self.FH if (bv or bold_val) else self.FB
        vs=vf.render(str(val),True,vc)
        vx=self.x+self.w-vs.get_width()-10
        if vx < self.x+22+ks.get_width()+8:
            vx=self.x+22+ks.get_width()+8
        self.screen.blit(vs,(vx,y))

    def _zone_row(self,y,icon,label,count,color,bg):
        # Colored dot + label pill
        pw,ph=60,17
        pr=pygame.Rect(self.x+8,y+1,pw,ph)
        pygame.draw.rect(self.screen,bg,pr,border_radius=8)
        pygame.draw.rect(self.screen,color,pr,1,border_radius=8)
        dot=self.FS.render("●",True,color)
        self.screen.blit(dot,(self.x+10,y+1+(ph-dot.get_height())//2))
        lb=self.FS.render(label,True,color)
        self.screen.blit(lb,(self.x+22,y+1+(ph-lb.get_height())//2))
        # Count right
        cs=self.FH.render(f"{count:,}",True,color)
        self.screen.blit(cs,(self.x+self.w-cs.get_width()-10,y+2))

    def _ctrl_cell(self,x,y,w,h,key,desc):
        # Key badge
        bh=16
        ks=self.FM.render(key,True,SB_WHITE)
        bw=max(ks.get_width()+10,30)
        br=pygame.Rect(x,y+(h-bh)//2,bw,bh)
        pygame.draw.rect(self.screen,BADGE_BG,br,border_radius=3)
        pygame.draw.rect(self.screen,BADGE_BD,br,1,border_radius=3)
        self.screen.blit(ks,(x+5,y+(h-bh)//2+(bh-ks.get_height())//2))
        # Description
        ds=self.FX.render(desc,True,SB_TEXT)
        dx=x+bw+5
        if dx+ds.get_width() <= x+w:
            self.screen.blit(ds,(dx,y+(h-ds.get_height())//2))

    def _pbar(self,frac,y):
        bx,bw,bh=self.x+10,self.w-20,10
        pygame.draw.rect(self.screen,(45,42,38),(bx,y,bw,bh),border_radius=5)
        fw=int(bw*min(max(frac,0),1.0))
        if fw>0:
            col=SB_RED if frac>.5 else (SB_AMBER if frac>.2 else SB_GREEN)
            pygame.draw.rect(self.screen,col,(bx,y,fw,bh),border_radius=5)
        pygame.draw.rect(self.screen,SB_BORDER,(bx,y,bw,bh),1,border_radius=5)

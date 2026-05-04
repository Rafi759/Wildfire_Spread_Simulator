"""
Wildfire Spread Simulator — CSE316 AI Lab
Run: python main.py

Controls:
  Left Click    Ignite fire        Right Click   Clear tree
  SPACE         Start/Pause        R             Reset
  F             Add firefighter    1/2           BFS/DFS
  WASD          Wind direction     N             No wind
  +/-           Speed              ESC           Quit
"""
import pygame, sys

def main():
    pygame.init()
    from config import SCREEN_W,SCREEN_H
    screen=pygame.display.set_mode((SCREEN_W,SCREEN_H),pygame.RESIZABLE)
    pygame.display.set_caption("Wildfire Spread Simulator — CSE316")
    from ui.menu import MenuScreen
    settings=MenuScreen(screen).run()
    from simulation.game import Game
    Game(settings=settings).run()
    pygame.quit(); sys.exit()

if __name__=="__main__":
    main()

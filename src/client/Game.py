from src.client import EventHandler, Network
import pygame

class Game:
    def __init__(self):
        
        self.running = True
        self.EventHandler = EventHandler.EventHandler(60)
        self.Network = Network.Network("127.0.0.1", 5002)

    def draw_frame(self):
        self.EventHandler.draw_rect(
            pygame.Rect(0, 0, 50, 50),
            (255, 0, 0)
        )

    def start_game_loop(self):
        
        while self.running:

            self.EventHandler.tick()
            self.draw_frame()
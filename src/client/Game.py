from src.client import EventHandler, Network
import pygame

class Game:
    def __init__(self):
        
        self.running = True
        self.EventHandler = EventHandler.EventHandler()
        self.Network = Network.Network("127.0.0.1", 5002)

    def game_loop(self):
        
        while self.running:

            self.EventHandler.tick()
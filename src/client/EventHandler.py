from src.client import Objects
import pygame

class EventHandler:
    def __init__(
        self,
        fps: int
    ):
        self.clock = pygame.time.Clock()
        self.fps = fps

        self.delta_time: int | float # In seconds

        self.keys: list[bool] = []
        self.events: list[pygame.event.Event] = []

    def tick(self):

        self.delta_time = self.clock.tick(self.fps) / 1000
        self.keys = pygame.key.get_pressed()
        self.events = pygame.event.get()

        for event in self.events:
            if event.type == pygame.QUIT:
                Objects.game_object.running = False
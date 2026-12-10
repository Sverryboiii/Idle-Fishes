from src.server.Settings import settings
from src.server import events

class Tick:
    def __init__(self):
        pass

    def start_tick_loop(self):
        try:
            pass
        except events.CloseEvent:
            return

tick = Tick()
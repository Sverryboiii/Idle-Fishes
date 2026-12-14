running = True

class CloseEvent(Exception):
    def __init__(self, message):
        self.message = message
        print(self.message)
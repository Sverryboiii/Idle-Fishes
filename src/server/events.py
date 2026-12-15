running = True

class CloseEvent(Exception):
    def __init__(self, message):
        self.message = message
        print(self.message)

class Objects:
    def __init__(self):

        """
            self.players is the single object where all players are stored.

            Layout:
            {
                UUID: PlayerObject
            }
        """
        self.players = {}
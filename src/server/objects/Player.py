from typing import Any

class Player:
    def __init__(
            self,
            uuid: int,
            name: str
    ):

        self.UUID: int = uuid
        self.name: str = name
        self.fish: dict[int, dict[int, int]] = {} # {FISH_ID: {RARITY: AMOUNT}}
        """
        Gear:
            Fishing Rod,
            Fishing Line,
            Fishing Bobber,
            Fishing Bait
        """
        self.gear: dict[int, Any] = {}

    def login(self, uuid: int, password: str) -> bool:
        pass
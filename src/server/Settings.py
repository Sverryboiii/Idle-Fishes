from dataclasses import dataclass

@ dataclass
class Settings:
    tick_rate: int = 20

settings = Settings()
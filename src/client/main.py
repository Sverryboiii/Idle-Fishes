from src.client import Objects, Game

def main():
    Objects.game_object = Game.Game()
    Objects.game_object.start_game_loop()

if __name__ == "__main__":
    main()
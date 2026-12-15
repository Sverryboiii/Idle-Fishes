from src.server.Network import network
from src.server.CommandHandler import command_handler
from src.server.Tick import tick
from src.server import events, FileManager
import threading, sys, sqlite3

def main():

    FileManager.register_database()

    server_thread = threading.Thread(target=network.start_server)
    ticking_thread = threading.Thread(target=tick.start_tick_loop)
    command_handler_thread = threading.Thread(target=command_handler.start_command_loop)

    try:
        server_thread.start()
        ticking_thread.start()
        command_handler_thread.start()
    except events.CloseEvent:
        pass

    sys.exit()

if __name__ == "__main__":
    main()
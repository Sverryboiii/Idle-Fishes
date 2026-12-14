from src.server import events
from typing import Callable

def shutdown(*_):
    if len(_) != 0:
        print("May not have any arguments with the shutdown command!")
        return

    raise events.CloseEvent("Shutting server down...")

def change_setting(setting: str = "None", value: str = ""):
    if setting == "None":
        print("You must choose a setting to change!")
        return
    if setting in ["showall", "help"]:
        print("The 'set' command can be used to change settings for this server (like tick rate).")
        return
    if not value:
        print("You must choose a value!")
        return

commands: dict[str, Callable] = {
    "exit": shutdown
}
from src.server import Commands, events

class CommandHandler:
    def __init__(self):
        pass

    def handle_command(self, command):

        base_command = command.split(" ")[0]
        subcommands = command.split(" ")[1:]

        command_function = Commands.commands.get(base_command)
        if not command_function:
            print(f"Command '{base_command}' not found.")
            return

        command_function(*subcommands)

    def start_command_loop(self):
        try:
            while events.running:
                self.handle_command(input(">> "))
        except events.CloseEvent:
            return

command_handler: CommandHandler = CommandHandler()
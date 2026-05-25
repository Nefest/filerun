from running.config import Config
from running.security import PathSecurity
from running.manager import FileManager
from running.cli import CommandLineInterface

def main():
    config = Config("config.json")
    security = PathSecurity(config.workspace)
    manager = FileManager(config.workspace, security)
    cli = CommandLineInterface(manager)
    cli.start()

if __name__ == "__main__":
    main()
import shlex

class CommandLineInterface:
    def __init__(self, manager):
        self.manager = manager
        self.running = True

    def start(self):
        self._print_welcome()

        while self.running:
            try:
                command_line = input(f"fm:{self.manager.get_relative_path()} > ").strip()

                if not command_line:
                    continue

                self._handle_command(command_line)

            except Exception as error:
                print(f"Ошибка: {error}")

    def _print_welcome(self):
        print("Базовый файловый менеджер")
        print("Введите help для просмотра команд.")
        print("Рабочая директория изолирована от остальной файловой системы.")
        print()

    def _handle_command(self, command_line: str):
        parts = shlex.split(command_line)

        if not parts:
            return

        command = parts[0]
        args = parts[1:]

        if command == "help":
            self._print_help()

        elif command == "where":
            print(self.manager.get_relative_path())

        elif command == "show":
            items = self.manager.list_items()
            if items:
                for item in items:
                    print(item)
            else:
                print("[Директория пуста]")

        elif command == "jump":
            self._require_args(args, 1)
            print(self.manager.go_to(args[0]))

        elif command == "home":
            print(self.manager.go_home())

        elif command == "mkdir":
            self._require_args(args, 1)
            print(self.manager.make_dir(args[0]))

        elif command == "rmdir":
            self._require_args(args, 1)
            print(self.manager.remove_dir(args[0]))

        elif command == "rmtree":
            self._require_args(args, 1)
            print(self.manager.remove_dir_tree(args[0]))

        elif command == "touch":
            self._require_args(args, 1)
            print(self.manager.create_file(args[0]))

        elif command == "read":
            self._require_args(args, 1)
            print(self.manager.read_file(args[0]))

        elif command == "write":
            self._require_args(args, 2)
            path = args[0]
            text = " ".join(args[1:])
            print(self.manager.write_file(path, text, append=False))

        elif command == "add":
            self._require_args(args, 2)
            path = args[0]
            text = " ".join(args[1:])
            print(self.manager.write_file(path, text, append=True))

        elif command == "del":
            self._require_args(args, 1)
            print(self.manager.delete_file(args[0]))

        elif command == "copy":
            self._require_args(args, 2)
            print(self.manager.copy_file(args[0], args[1]))

        elif command == "move":
            self._require_args(args, 2)
            print(self.manager.move_file(args[0], args[1]))

        elif command == "name":
            self._require_args(args, 2)
            print(self.manager.rename(args[0], args[1]))

        elif command in ["exit", "quit"]:
            self.running = False
            print("Работа файлового менеджера завершена.")

        else:
            print("Неизвестная команда. Введите help для справки.")

    def _require_args(self, args, count: int):
        if len(args) < count:
            raise ValueError(f"Недостаточно аргументов. Требуется: {count}")

    def _print_help(self):
        print("""
Доступные команды:

  help
      Показать справку.

  where
      Показать текущую директорию относительно рабочей папки.

  show
      Показать содержимое текущей директории.

  jump <путь>
      Перейти в другую директорию внутри рабочей папки.

  home
      Вернуться в корень рабочей директории.

  mkdir <путь>
      Создать директорию.

  rmdir <путь>
      Удалить пустую директорию.

  rmtree <путь>
      Удалить директорию вместе со всем содержимым.

  touch <файл>
      Создать пустой файл.

  read <файл>
      Прочитать файл.

  write <файл> <текст>
      Записать текст в файл с перезаписью содержимого.

  add <файл> <текст>
      Добавить текст в конец файла.

  del <файл>
      Удалить файл.

  copy <откуда> <куда>
      Скопировать файл.

  move <откуда> <куда>
      Переместить файл или директорию.

  name <старое_имя> <новое_имя>
      Переименовать файл или директорию.

  exit / quit
      Завершить работу.
""")
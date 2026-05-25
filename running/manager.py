from pathlib import Path
import shutil

class FileManager:
    def __init__(self, workspace: Path, security):
        self.workspace = workspace.resolve()
        self.current_dir = self.workspace
        self.security = security

    def get_relative_path(self) -> str:
        relative = self.current_dir.relative_to(self.workspace)
        if str(relative) == ".":
            return "/"
        return "/" + str(relative).replace("\\", "/")

    def list_items(self) -> list[str]:
        items = []

        for item in sorted(self.current_dir.iterdir()):
            if item.is_dir():
                items.append(f"[DIR]  {item.name}")
            else:
                items.append(f"[FILE] {item.name}")

        return items

    def go_to(self, path: str) -> str:
        target = self.security.resolve_path(self.current_dir, path)

        if not target.exists():
            raise FileNotFoundError("Директория не найдена.")

        if not target.is_dir():
            raise NotADirectoryError("Указанный путь не является директорией.")

        self.current_dir = target
        return f"Текущая директория: {self.get_relative_path()}"

    def go_home(self) -> str:
        self.current_dir = self.workspace
        return "Переход в корневую рабочую директорию."

    def make_dir(self, path: str) -> str:
        target = self.security.resolve_path(self.current_dir, path)
        target.mkdir(parents=True, exist_ok=False)
        return f"Директория создана: {target.name}"

    def remove_dir(self, path: str) -> str:
        target = self.security.resolve_path(self.current_dir, path)

        if not target.exists():
            raise FileNotFoundError("Директория не найдена.")

        if not target.is_dir():
            raise NotADirectoryError("Указанный путь не является директорией.")

        if target == self.workspace:
            raise PermissionError("Нельзя удалить корневую рабочую директорию.")

        target.rmdir()
        return f"Пустая директория удалена: {target.name}"

    def remove_dir_tree(self, path: str) -> str:
        target = self.security.resolve_path(self.current_dir, path)

        if not target.exists():
            raise FileNotFoundError("Директория не найдена.")

        if not target.is_dir():
            raise NotADirectoryError("Указанный путь не является директорией.")

        if target == self.workspace:
            raise PermissionError("Нельзя удалить корневую рабочую директорию.")

        shutil.rmtree(target)
        return f"Директория и всё её содержимое удалены: {target.name}"

    def create_file(self, path: str) -> str:
        target = self.security.resolve_path(self.current_dir, path)

        if target.exists():
            raise FileExistsError("Файл или директория с таким именем уже существует.")

        target.parent.mkdir(parents=True, exist_ok=True)
        target.touch()
        return f"Файл создан: {target.name}"

    def read_file(self, path: str) -> str:
        target = self.security.resolve_path(self.current_dir, path)

        if not target.exists():
            raise FileNotFoundError("Файл не найден.")

        if not target.is_file():
            raise IsADirectoryError("Указанный путь является директорией.")

        with open(target, "r", encoding="utf-8") as file:
            content = file.read()

        return content if content else "[Файл пуст]"

    def write_file(self, path: str, text: str, append: bool = False) -> str:
        target = self.security.resolve_path(self.current_dir, path)

        if target.exists() and not target.is_file():
            raise IsADirectoryError("Нельзя записывать текст в директорию.")

        target.parent.mkdir(parents=True, exist_ok=True)

        mode = "a" if append else "w"

        with open(target, mode, encoding="utf-8") as file:
            file.write(text + "\n")

        if append:
            return f"Текст добавлен в файл: {target.name}"

        return f"Файл перезаписан: {target.name}"

    def delete_file(self, path: str) -> str:
        target = self.security.resolve_path(self.current_dir, path)

        if not target.exists():
            raise FileNotFoundError("Файл не найден.")

        if not target.is_file():
            raise IsADirectoryError("Указанный путь является директорией.")

        target.unlink()
        return f"Файл удалён: {target.name}"

    def copy_file(self, source: str, destination: str) -> str:
        source_path = self.security.resolve_path(self.current_dir, source)
        destination_path = self.security.resolve_path(self.current_dir, destination)

        if not source_path.exists():
            raise FileNotFoundError("Исходный файл не найден.")

        if not source_path.is_file():
            raise IsADirectoryError("Копировать этой командой можно только файлы.")

        if destination_path.exists() and destination_path.is_dir():
            destination_path = destination_path / source_path.name

        destination_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_path, destination_path)

        return f"Файл скопирован: {source_path.name} -> {destination_path.name}"

    def move_file(self, source: str, destination: str) -> str:
        source_path = self.security.resolve_path(self.current_dir, source)
        destination_path = self.security.resolve_path(self.current_dir, destination)

        if not source_path.exists():
            raise FileNotFoundError("Исходный файл не найден.")

        if destination_path.exists() and destination_path.is_dir():
            destination_path = destination_path / source_path.name

        destination_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(source_path), str(destination_path))

        return f"Объект перемещён: {source_path.name} -> {destination_path.name}"

    def rename(self, old_name: str, new_name: str) -> str:
        old_path = self.security.resolve_path(self.current_dir, old_name)
        new_path = self.security.resolve_path(self.current_dir, new_name)

        if not old_path.exists():
            raise FileNotFoundError("Объект для переименования не найден.")

        if new_path.exists():
            raise FileExistsError("Объект с новым именем уже существует.")

        old_path.rename(new_path)
        return f"Переименовано: {old_path.name} -> {new_path.name}"
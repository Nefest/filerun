from pathlib import Path

class PathSecurity:
    def __init__(self, root: Path):
        self.root = root.resolve()

    def resolve_path(self, current_dir: Path, user_path: str) -> Path:
        if not user_path:
            return current_dir

        candidate = Path(user_path)

        if candidate.is_absolute():
            target = candidate.resolve()
        else:
            target = (current_dir / candidate).resolve()

        self._check_inside_workspace(target)
        return target

    def _check_inside_workspace(self, path: Path) -> None:
        try:
            path.relative_to(self.root)
        except ValueError:
            raise PermissionError("Запрещено выходить за пределы рабочей директории.")
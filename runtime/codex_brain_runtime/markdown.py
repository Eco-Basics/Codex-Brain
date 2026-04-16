from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class MarkdownDocument:
    path: Path
    frontmatter: str
    body: str

    @property
    def has_frontmatter(self) -> bool:
        return bool(self.frontmatter)

    @property
    def text(self) -> str:
        return f"{self.frontmatter}{self.body}"

    def with_body(self, body: str) -> "MarkdownDocument":
        return MarkdownDocument(path=self.path, frontmatter=self.frontmatter, body=body)


def resolve_vault_path(vault_root: Path, relative_path: str | Path) -> Path:
    root = vault_root.resolve()
    candidate = Path(relative_path)
    if candidate.is_absolute():
        resolved = candidate.resolve()
    else:
        resolved = (root / candidate).resolve()

    if resolved != root and root not in resolved.parents:
        raise ValueError(f"path escapes vault root: {relative_path}")
    return resolved


def split_frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---\n"):
        return "", text

    lines = text.splitlines(keepends=True)
    for index in range(1, len(lines)):
        if lines[index].strip() in {"---", "..."}:
            frontmatter = "".join(lines[: index + 1])
            body = "".join(lines[index + 1 :])
            return frontmatter, body
    return "", text


def read_markdown(vault_root: Path, relative_path: str | Path) -> MarkdownDocument:
    path = resolve_vault_path(vault_root, relative_path)
    text = path.read_text(encoding="utf-8")
    frontmatter, body = split_frontmatter(text)
    return MarkdownDocument(path=path, frontmatter=frontmatter, body=body)


def write_markdown(document: MarkdownDocument) -> None:
    document.path.parent.mkdir(parents=True, exist_ok=True)
    document.path.write_text(document.text, encoding="utf-8")


def list_markdown(vault_root: Path, relative_dir: str | Path = ".") -> list[Path]:
    directory = resolve_vault_path(vault_root, relative_dir)
    if not directory.exists():
        return []
    if directory.is_file():
        return [directory] if directory.suffix == ".md" else []
    return sorted(path for path in directory.rglob("*.md") if path.is_file())

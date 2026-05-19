"""Report generation placeholders."""

from __future__ import annotations

from pathlib import Path


def write_text_report(title: str, sections: dict[str, str], output_path: str | Path) -> Path:
    """Write a simple markdown report."""
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    lines = [f"# {title}", ""]
    for heading, body in sections.items():
        lines.extend([f"## {heading}", "", body, ""])
    output.write_text("\n".join(lines), encoding="utf-8")
    return output

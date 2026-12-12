"""Sustituye textos visibles y sus referencias de cotización en la página."""
import argparse
import re
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path


class Editor(HTMLParser):
    def __init__(self, source, old, new):
        super().__init__()
        self.lines = source.splitlines(keepends=True)
        self.old = old
        self.new = escape(new, quote=False)
        self.changes = []
        self.feed(source)

    def handle_data(self, data):
        if not data.strip() or self.old not in data:
            return
        if "@" in data:
            raise SystemExit("El cambio afecta un correo. Revisa el HTML manualmente.")
        row, col = self.getpos()
        start = sum(map(len, self.lines[:row - 1])) + col
        self.changes.append((start, start + len(data), data.replace(self.old, self.new)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("actual")
    parser.add_argument("nuevo")
    parser.add_argument("--guardar", action="store_true")
    args = parser.parse_args()
    if not args.actual.strip() or not args.nuevo.strip() or "@" in args.actual:
        parser.error("Usa textos completos y no vacíos. Revisa el correo manualmente.")
    path = Path(__file__).resolve().parents[1] / "index.html"
    source = path.read_text(encoding="utf-8")
    editor = Editor(source, args.actual, args.nuevo)
    if not editor.changes:
        parser.error("Texto no encontrado. Usa un fragmento literal de una sola línea.")
    for start, end, replacement in reversed(editor.changes):
        print(source[start:end].strip(), "→", unescape(replacement.strip()))
        source = source[:start] + replacement + source[end:]
    def sync_interest(match):
        value = unescape(match.group(1)).replace(args.actual, args.nuevo)
        return f'data-interest="{escape(value)}"'

    source = re.sub(r'data-interest="([^"]*)"', sync_interest, source)
    if args.guardar:
        path.write_text(source, encoding="utf-8")

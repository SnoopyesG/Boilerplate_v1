from __future__ import annotations
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.rule import Rule

console = Console()

COLORS = {
    "EXTREM": "red",
    "WIDERSPRUCH": "magenta",
    "NEG_NEG": "bright_red",
    "UNSCHAERFE": "yellow",
    "FREMDSIGNAL": "cyan",
}

def color_for(rule: str) -> str:
    return COLORS.get(rule.upper(), "white")

def titled_panel(title: str, body: str):
    console.print(Panel.fit(body, title=title, border_style="blue"))

def simple_table(title: str, columns: list[str]) -> Table:
    t = Table(title=title, title_style="bold cyan", header_style="bold white")
    for c in columns: t.add_column(c)
    return t

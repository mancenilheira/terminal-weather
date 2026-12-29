#!/usr/bin/env python3
"""terminal-weather: Visualize your project's health as a terminal weather report."""

import os
import subprocess
import sys
import time
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich import box

console = Console()

# ── Git‑local metrics ───────────────────────────────────────────────────────

def _run_git(*args):
    """Run `git <args>` and return stripped stdout."""
    try:
        result = subprocess.run(
            ["git", *args],
            capture_output=True,
            text=True,
            timeout=10,
            cwd=os.path.dirname(os.path.abspath(__file__)) + "/..",
        )
        if result.returncode != 0:
            return ""
        return result.stdout.strip()
    except Exception:
        return ""


def _git(*args):
    return _run_git(*args).splitlines()


def commit_frequency():
    """ commits per day over the last 30 days """
    try:
        lines = _git("log", "--oneline", "--since=30.days.ago")
        if not lines:
            return 0
        return sum(1 for l in lines if l.strip())
    except Exception:
        return 0


def pull_request_activity():
    """Count merged PRs in last 7 days (via git log messages)."""
    try:
        lines = _git("log", "--oneline", "--grep=Merge pull request", "--since=7.days.ago")
        return sum(1 for l in lines if l.strip())
    except Exception:
        return 0


def branch_complexity():
    """Number of local branches (simple count)."""
    try:
        lines = _git("branch", "--list", "local")
        return len([l for l in lines if l.startswith("*") or l.strip()])
    except Exception:
        return 1


def file_type_distribution():
    """Return a dict of file extensions -> count in the repo."""
    try:
        result = subprocess.run(
            ["git", "ls-files", "--", "*.*"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        files = result.stdout.strip().splitlines()
        dist = {}
        for f in files:
            ext = f.rsplit(".", 1)[-1].lower()
            dist[ext] = dist.get(ext, 0) + 1
        return dist
    except Exception:
        return {}


# ── Weather metaphor ────────────────────────────────────────────────────────

WEATHER_MODES = {
    "sunny": ("Sunny", "Project is active but balanced. Recent commits, few open PRs, good file variety."),
    "moonlit": ("Moonlit", "Quiet period. Few recent changes, simple structure, low activity. Good for focused work."),
    "stormy": ("Stormy", "Heavy dev activity. Many open PRs, complex branch structure, frequent commits."),
    "rainy": ("Rainy", "Steady development. Active PRs, focused file set, moderate commit rate."),
    "rainbow": ("Rainbow", "Well rounded project. Diverse file types indicate a full-stack or multi-purpose repo."),
    "partly_cloudy": ("Partly Cloudy", "Moderate activity with balanced structure."),
}


def interpret_weather(metrics):
    """Convert metrics into a weather mode key."""
    freq = metrics["commit_freq"]
    branches = metrics["branches"]
    prs = metrics["pr_activity"]
    dist = metrics["file_dist"]

    # Commit frequency scoring
    if freq >= 5:
        commit_score = "high"
    elif freq >= 2:
        commit_score = "medium"
    else:
        commit_score = "low"

    # Branch complexity
    if branches >= 10:
        branch_score = "complex"
    elif branches >= 3:
        branch_score = "moderate"
    else:
        branch_score = "simple"

    # PR activity
    if prs >= 3:
        pr_score = "busy"
    elif prs >= 1:
        pr_score = "active"
    else:
        pr_score = "quiet"

    # File diversity
    unique_exts = len(dist)
    if unique_exts >= 8:
        diversity_score = "rich"
    elif unique_exts >= 4:
        diversity_score = "moderate"
    else:
        diversity_score = "focused"

    # Compute overall weather
    if commit_score == "high" and pr_score == "quiet" and branch_score in ("simple", "moderate") and diversity_score in ("rich", "moderate"):
        return "sunny"
    elif commit_score == "low" and pr_score == "quiet" and branch_score == "simple":
        return "moonlit"
    elif commit_score == "high" and pr_score == "busy" and branch_score == "complex":
        return "stormy"
    elif commit_score == "medium" and pr_score == "active" and diversity_score == "focused":
        return "rainy"
    elif diversity_score == "rich":
        return "rainbow"
    else:
        return "partly_cloudy"


def weather_info(mode_key):
    """Return (label, description) for a given mode key."""
    if mode_key in WEATHER_MODES:
        label, desc = WEATHER_MODES[mode_key]
        return (label, desc)
    return ("Unknown", "Could not determine weather mode.")


# ── Rich TUI ───────────────────────────────────────────────────────────────

def draw_weather_panel(mode_key):
    label, description = weather_info(mode_key)
    panel = Panel(
        f"[bold cyan]{description}[/bold cyan]",
        title=f"[bold white]{label}[/bold white] Terminal Weather",
        subtitle=f"Updated {datetime.now().strftime('%H:%M:%S')}",
        box=box.HEAVY,
        border_style="white",
    )
    return panel


def main():
    console.print(
        Panel(
            "[bold green]terminal-weather[/bold green]\n"
            "A TUI that visualizes your project as a terminal weather report.\n"
            "Running display... (Press Ctrl+C to exit)",
            box=box.DOUBLE,
            border_style="green",
        )
    )

    try:
        while True:
            metrics = {
                "commit_freq": commit_frequency(),
                "branches": branch_complexity(),
                "pr_activity": pull_request_activity(),
                "file_dist": file_type_distribution(),
            }
            mode_key = interpret_weather(metrics)
            panel = draw_weather_panel(mode_key)

            console.clear()
            console.print(panel)
            console.print(f"\n[dim]Press Ctrl+C to exit. Last updated: {datetime.now().strftime('%H:%M:%S')}[/dim]")
            time.sleep(30)
    except KeyboardInterrupt:
        console.print("\n[italic]Goodbye! ☁️[/italic]")


if __name__ == "__main__":
    main()
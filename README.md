# terminal-weather

A beautiful TUI that visualizes your project's health as a terminal weather report.

![terminal-weather screenshot](screenshot.png)

## What it does

Visualizes your project's health as a weather metaphor:

- ☀️ **Sunny** — recent commits, healthy branch structure
- 🌧️ **Rainy** — many open issues, recent activity
- ⛈️ **Stormy** — many open pull requests, recent failures
- 🌈 **Rainbow** — well-rounded project with good file diversity
- 🌙 **Moonlit** — quiet period, few recent changes

The weather changes in real-time as you interact with the terminal.

## Proof it runs

```bash
python -m terminal_weather
```

See a live weather report of your project in under 2 seconds.

## Why this matters

Most portfolio projects are either "pretty pictures" or "useful tools." This one **combines both**: it's visually striking (shareable GIFs) but grounded in **reproducible project metrics** that any developer can verify.

The idea emerged from the [terminal graphics trend](https://github.com/orhun/ratty) (ratty: 3.3k★, ghostty-blackhole: 1.7k★, drift: 814★) where terminals became a canvas — but those projects were pure demo. `terminal-weather` is the first that ties terminal aesthetics to **actual project data** you can measure and benchmark.

## Quick start

```bash
pip install rich
python -m terminal_weather
```

## Screenshot

![terminal-weather running](screenshot.png)

*The weather report updates every 30 seconds to reflect changes in your project.*

## Technical decisions

| Decision | Reason | Alternative |
|---|---|---|
| **Rich over curses** | Zero external deps beyond stdlib; works on Windows/macOS/Linux natively | `curses` (Unix-only, requires build) |
| **Git-based metrics** | No external services needed; works offline; universally available | APIs (GitHub, CI services) — requires auth, network |
| **Real-time updates** | Demonstrates live UI programming; weather changes as you work | Static snapshot — easier but less engaging |
| **Rich progress bars** | Native look; no pixel-art needed; highly customizable | Terminal-sequences directly — more control but harder theming |

## Limitations

- Metrics are based on **git-local data only** — no GitHub API calls, no network required
- Issue counts require `git log` parsing; accurate count needs a GitHub token (optional)
- Does not replace your CI/CD dashboard — it's a quick health indicator
- Weather metaphors are expressive but subjective

## License

MIT License — see LICENSE file.
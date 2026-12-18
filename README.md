# AI Search Algorithms — Interactive Visualizer

An interactive visualizer for search algorithms — uninformed (**BFS**, **DFS**, **UCS**, **DLS**, **IDS**) and informed (**Greedy**, **A\***, **RBFS**) and local search (**Hill Climbing**, **Simulated Annealing**) — applied to two classic problems: **Vacuum Cleaner** and **8-Puzzle**. Step through each algorithm's expansion order, compare them side by side, and see where they differ in optimality, memory use and completeness.

**Live demo:** https://truongkhacnhatphi.github.io/AI_algorithms/

The search logic is plain Python. The web interface is static HTML, and it runs the Python code directly in your browser with [Pyodide](https://pyodide.org), so no backend server is needed.

---

## Features

- **Problem picker** — the home page shows the two problems; open one, then choose an algorithm inside.
  Each problem has its own link (`#vacuum`, `#puzzle8`).
- **Two problems**
  - *Vacuum Cleaner* — two rooms, robot position and dirt are configurable.
  - *8-Puzzle* — presets, random shuffles, and a solvability check.
- **Ten algorithms** — BFS, DFS, UCS, DLS (adjustable depth limit), IDS, Greedy Best-First, A\*, Recursive Best-First (RBFS), Hill Climbing (HC) and Simulated Annealing (SA).
- **Two views** — *Solution Path* (the final route) and *Search Trace* (every node expanded).
- **Hand trace (8-Puzzle)** — for every expanded node: the pop and goal test, each successor (added or skipped, and why), and the frontier after the step in pop order with its g / h / f values, plus a full hand-trace table. Recorded for the first 400 expansions.
- **Playback controls** — step, play/pause, scrub, and four speeds. Keyboard: `Space` to play/pause, `←` / `→` to step.
- **Metrics** — solution length, total path cost, nodes expanded and generated, maximum frontier size, and runtime.
- **Comparison table** — all ten algorithms on the current problem, with optimal values highlighted. Click a row to load that algorithm.

## Algorithms

| Algorithm | Frontier | Complete | Optimal | Time | Space |
|-----------|----------|:--------:|:-------:|------|-------|
| **BFS** — Breadth-First Search | Queue (FIFO) | Yes | Yes (unit costs) | O(b^d) | O(b^d) |
| **DFS** — Depth-First Search | Stack (LIFO) | No (infinite spaces) | No | O(b^m) | O(bm) |
| **UCS** — Uniform Cost Search | Priority queue | Yes | Yes | O(b^(1+⌊C\*/ε⌋)) | O(b^(1+⌊C\*/ε⌋)) |
| **DLS** — Depth-Limited Search | Stack, depth-capped | No (if the solution is deeper than the limit) | No | O(b^l) | O(bl) |
| **IDS** — Iterative Deepening Search | Repeated DLS with limit 0, 1, 2, … | Yes | Yes (unit costs) | O(b^d) | O(bd) |
| **Greedy** — Greedy Best-First Search | Priority queue by h(n) | No (on infinite spaces) | No | O(b^m) | O(b^m) |
| **A\*** — A* Search | Priority queue by f(n) = g(n) + h(n) | Yes | Yes (admissible h) | O(b^d) worst case | O(b^d) worst case |
| **RBFS** — Recursive Best-First Search | Recursion with f-limit (backed-up f) | Yes | Yes (admissible h) | O(b^d) worst case | O(bd) |
| **HC** — Hill Climbing | One state, move to best neighbor | No (local maxima) | No | depends on the path | O(1) |
| **SA** — Simulated Annealing | One state, random neighbor, cooling T | No (no guarantee) | No | depends on the schedule | O(1) |

`b` = branching factor, `d` = depth of the shallowest goal, `m` = maximum depth, `l` = depth limit, `g(n)` = path cost so far, `h(n)` = heuristic estimate, `C\*` = optimal cost, `ε` = minimum step cost. Greedy, A\* and RBFS use the heuristic defined for each problem: Manhattan distance for 8-Puzzle and dirty-room count for Vacuum. HC and SA maximize a value `local_value(s)` (= −h for 8-Puzzle; for Vacuum, the value from the Buổi 10 notebook: −(dirty rooms + 1 if the other room is dirty)).

## Project structure

```
AI_algorithms/
├── index.html                      # Web interface (GitHub Pages entry point)
├── ai_search/                      # Core Python package, shared by web and desktop
│   ├── algorithms/
│   │   ├── astar.py
│   │   ├── bfs.py
│   │   ├── dfs.py
│   │   ├── dls.py
│   │   ├── greedy.py
│   │   ├── hand_trace.py           # Opt-in per-node detail for the hand trace
│   │   ├── local_search.py         # Hill Climbing and Simulated Annealing
│   │   ├── rbfs.py                 # Recursive Best-First Search
│   │   ├── ids.py
│   │   └── ucs.py
│   ├── problems.py                 # Problem definitions (Vacuum, 8-Puzzle)
│   └── web_bridge.py               # JSON bridge used by the web interface
├── desktop/                        # Desktop interface (pygame)
│   ├── core/                       # Shared window, theme and algorithm registry
│   ├── vacuum/                     # Vacuum Cleaner windows (one file per algorithm group)
│   │   ├── bfs_dfs.py
│   │   ├── ucs_dls.py
│   │   ├── ids_greedy_astar.py
│   │   ├── local_search.py
│   │   └── rbfs.py
│   └── puzzle8/                    # 8-Puzzle windows
│       ├── bfs_dfs.py
│       ├── ucs_dls.py
│       ├── ids_greedy_astar.py
│       ├── local_search.py
│       └── rbfs.py
├── .github/workflows/deploy.yml    # Builds and deploys to GitHub Pages
├── requirements.txt                # Desktop dependencies
└── .gitignore
```

## Getting started

### Web version (run locally)

Browsers cannot load `.py` files over `file://`, so serve the folder over HTTP:

```bash
python -m http.server 8000
```

Then open <http://localhost:8000>. The first load downloads the Pyodide runtime from a CDN, so an internet connection is required.

### Desktop version

Requires Python 3 with pygame (see `requirements.txt`). Each window shows one problem and one group of algorithms. Run the command from the repository root so that the `ai_search` package is found.

```bash
pip install -r requirements.txt
python -m desktop.vacuum.bfs_dfs            # Vacuum Cleaner — BFS, DFS
python -m desktop.vacuum.ucs_dls            # Vacuum Cleaner — UCS, DLS
python -m desktop.vacuum.ids_greedy_astar   # Vacuum Cleaner — IDS, Greedy, A*
python -m desktop.puzzle8.bfs_dfs           # 8-Puzzle — BFS, DFS
python -m desktop.puzzle8.ucs_dls           # 8-Puzzle — UCS, DLS
python -m desktop.puzzle8.ids_greedy_astar  # 8-Puzzle — IDS, Greedy, A*
python -m desktop.vacuum.local_search       # Vacuum Cleaner — Hill Climbing, Simulated Annealing
python -m desktop.puzzle8.local_search      # 8-Puzzle — Hill Climbing, Simulated Annealing
python -m desktop.vacuum.rbfs               # Vacuum Cleaner — RBFS
python -m desktop.puzzle8.rbfs              # 8-Puzzle — RBFS
```

## How it works

```
 Browser                                             
 ┌──────────────────────────┐   JSON    ┌───────────────────────────┐
 │ index.html               │ ────────▶ │ ai_search/web_bridge.py   │
 │ UI, SVG arena, controls  │ ◀──────── │  ├─ algorithms/*.py       │
 └──────────────────────────┘           │  └─ problems.py           │
           Pyodide (Python → WASM)      └───────────────────────────┘
```

- `ai_search/algorithms/` and `ai_search/problems.py` contain the search code. They know nothing about the UI.
- `web_bridge.py` runs a search and returns JSON: the result, frames for both views, and the comparison rows.
- `index.html` renders the frames as an animated SVG and handles the controls.
- `desktop/` uses the same package, drawn with pygame.

## Deployment

Every push to `main` runs `.github/workflows/deploy.yml`, which publishes `index.html` and `ai_search/` to GitHub Pages.

To enable it on a fork: **Settings → Pages → Build and deployment → Source: GitHub Actions**.

## Contributing

1. Fork the repository and create a branch for your change.
2. Keep the algorithm code in `ai_search/` free of UI dependencies.
3. Open a pull request describing the change and how you tested it.

## License

No license has been specified yet.

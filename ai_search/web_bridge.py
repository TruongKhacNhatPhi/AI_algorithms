"""
Cầu nối giữa giao diện HTML (index.html) và các thuật toán tìm kiếm.

index.html chạy file này trong trình duyệt thông qua Pyodide (Python được biên dịch
sang WebAssembly), nên toàn bộ code thuật toán (bfs.py, dfs.py, dls.py, ucs.py,
problems.py) vẫn là Python thuần và có thể host trên GitHub Pages.

Mọi hàm đều nhận và trả về chuỗi JSON để ranh giới JS <-> Python đơn giản.
"""
import json

from ai_search.algorithms.astar import AStar
from ai_search.algorithms.bfs import BFS
from ai_search.algorithms.dfs import DFS
from ai_search.algorithms.dls import DLS
from ai_search.algorithms.greedy import Greedy
from ai_search.algorithms.ids import IDS
from ai_search.algorithms.ucs import UCS
from ai_search.problems import GRAPH_PRESETS, PROBLEMS, Puzzle8Problem, VacuumProblem, WeightedGraphProblem

ALGORITHMS = {
    "BFS": {
        "run": BFS,
        "name": "Breadth-First Search",
        "structure": "Queue (FIFO)",
        "badge": "BFS · Optimal Step Count",
    },
    "DFS": {
        "run": DFS,
        "name": "Depth-First Search",
        "structure": "Stack (LIFO)",
        "badge": "DFS · Depth-First Traversal",
    },
    "UCS": {
        "run": UCS,
        "name": "Uniform Cost Search",
        "structure": "Priority Queue",
        "badge": "UCS · Lowest Path Cost",
    },
    "DLS": {
        "run": DLS,
        "name": "Depth-Limited Search",
        "structure": "Stack (Limited)",
        "badge": "DLS · Depth-Limited Search",
    },
    "IDS": {
        "run": IDS,
        "name": "Iterative Deepening Search",
        "structure": "Iterative Stack",
        "badge": "IDS · Iterative Deepening",
    },
    "Greedy": {
        "run": Greedy,
        "name": "Greedy Best-First Search",
        "structure": "Priority Queue (h)",
        "badge": "Greedy · Heuristic h(n)",
    },
    "A*": {
        "run": AStar,
        "name": "A* Search",
        "structure": "Priority Queue (g+h)",
        "badge": "A* · Optimal f(n) = g + h",
    },
}


def _problem(problem_id, preset):
    if problem_id == "graph":
        WeightedGraphProblem.set_preset(preset)
    return PROBLEMS[problem_id]


def _start(problem_id, start, preset):
    if problem_id == "graph":
        return GRAPH_PRESETS[preset]["start"]
    return tuple(start)


def _run(algo_id, problem, start, dls_limit):
    run = ALGORITHMS[algo_id]["run"]
    if algo_id == "DLS":
        return run(problem, start, limit=dls_limit)
    return run(problem, start)


def _path_cost(problem, res):
    if not res["found"]:
        return None
    if res.get("cost") is not None:
        return res["cost"]
    cost_fn = getattr(problem, "step_cost", lambda s, a, ns: 1)
    path, actions = res["path"], res["actions"]
    return sum(cost_fn(path[i], actions[i], path[i + 1]) for i in range(len(actions)))


def _search_frames(problem_id, res, algo_id, start):
    """Khung hình cho chế độ 'Search Trace' (từng bước mở rộng)."""
    structure = ALGORITHMS[algo_id]["structure"]
    frames = []
    for k, t in enumerate(res["trace"]):
        where = t["state"] if problem_id == "graph" else f"Depth {t['depth']}"
        extra = ""
        if "f" in t:
            extra = f" · f={t['f']} (g={t['g']}+h={t['h']})"
        elif "h" in t:
            extra = f" · h={t['h']}"
        elif "cost" in t:
            extra = f" · Cost: {t['cost']}"
        if "limit" in t:
            extra += f" · L={t['limit']}"
        cut_part = " [CUTOFF]" if t.get("cutoff") else ""
        frames.append({
            "state": t["state"],
            "action": t["action"],
            "hl": -1,
            "label": f"Expanding #{k + 1} ({where}) · {structure}: {t['frontier_size']}{extra}{cut_part}",
        })

    if res["found"] and problem_id != "graph":
        frames.append({
            "state": res["path"][-1],
            "action": res["actions"][-1] if res["actions"] else None,
            "hl": -1,
            "label": f"Goal Reached in {len(res['path']) - 1} steps.",
        })
    elif not res["found"]:
        last = res["trace"][-1]["state"] if res["trace"] else start
        if res.get("cutoff"):
            label = f"Cutoff: Reached depth limit (L = {res.get('limit')}). Increase limit."
        elif res["aborted"]:
            label = "Stopped: Limit reached."
        else:
            label = "No solution exists."
        frames.append({"state": last, "action": None, "hl": -1, "label": label})
    return frames


def _solution_frames(problem_id, problem, res):
    """Khung hình cho chế độ 'Solution Path' (đường đi lời giải)."""
    if not res["found"]:
        return []
    cost_fn = getattr(problem, "step_cost", lambda s, a, ns: 1)
    path, actions = res["path"], res["actions"]
    frames, cum = [], 0
    for i, s in enumerate(path):
        hl = path[i - 1].index(0) if (problem_id == "puzzle8" and i > 0) else -1
        act = actions[i - 1] if i > 0 else None
        if i > 0:
            cum += cost_fn(path[i - 1], act, s)
        if i == 0:
            label = problem.format_start(s)
        else:
            label = problem.format_step(act, i, i == len(path) - 1)
            if problem_id == "graph":
                label += f" (Cost: {cum})"
        frames.append({"state": s, "action": act, "hl": hl, "cost": cum, "label": label})
    return frames


def analyze(problem_id, algo_id, start=None, dls_limit=3, preset="classic"):
    """Chạy thuật toán đang chọn + so sánh cả 4 thuật toán trên cùng bài toán."""
    problem = _problem(problem_id, preset)
    st = _start(problem_id, start, preset)

    res = _run(algo_id, problem, st, dls_limit)

    rows = []
    for aid in ALGORITHMS:
        r = res if aid == algo_id else _run(aid, problem, st, dls_limit)
        rows.append({
            "id": aid,
            "name": ALGORITHMS[aid]["name"],
            "structure": f"Stack (L={dls_limit})" if aid == "DLS" else ALGORITHMS[aid]["structure"],
            "found": r["found"],
            "cutoff": bool(r.get("cutoff")),
            "steps": len(r["actions"]) if r["found"] else None,
            "cost": _path_cost(problem, r),
            "expanded": r["expanded"],
            "generated": r["generated"],
            "max_frontier": r["max_frontier"],
            "ms": r["ms"],
        })

    steps = [row["steps"] for row in rows if row["steps"] is not None]
    costs = [row["cost"] for row in rows if row["cost"] is not None]
    min_steps = min(steps) if steps else None
    min_cost = min(costs) if costs else None
    for row in rows:
        row["is_opt_steps"] = row["steps"] is not None and row["steps"] == min_steps
        row["is_opt_cost"] = row["cost"] is not None and row["cost"] == min_cost

    return {
        "result": {
            "found": res["found"],
            "aborted": res["aborted"],
            "cutoff": bool(res.get("cutoff")),
            "limit": res.get("limit"),
            "path": res["path"],
            "actions": res["actions"],
            "cost": _path_cost(problem, res),
            "expanded": res["expanded"],
            "generated": res["generated"],
            "max_frontier": res["max_frontier"],
            "ms": res["ms"],
        },
        "frames": {
            "solution": _solution_frames(problem_id, problem, res),
            "search": _search_frames(problem_id, res, algo_id, st),
        },
        "rows": rows,
        "inversions": Puzzle8Problem.inversions(st) if problem_id == "puzzle8" else None,
    }


def info():
    """Dữ liệu cấu hình để giao diện dựng các nút và sơ đồ đồ thị."""
    return {
        "problems": [{"id": pid, "name": cls.name} for pid, cls in PROBLEMS.items()],
        "algorithms": [
            {"id": aid, "name": a["name"], "structure": a["structure"], "badge": a["badge"]}
            for aid, a in ALGORITHMS.items()
        ],
        "vacuum_default": list(VacuumProblem.default_start),
        "puzzle_default": list(Puzzle8Problem.default_start),
        "puzzle_goal": list(Puzzle8Problem.goal),
        "graph_presets": {
            key: {
                "name": p["name"],
                "start": p["start"],
                "goal": p["goal"],
                "pos": {n: list(xy) for n, xy in p["pos"].items()},
                "edges": [list(e) for e in p["edges"]],
            }
            for key, p in GRAPH_PRESETS.items()
        },
    }


def shuffle(moves):
    """Tạo trạng thái 8-puzzle có thể giải được bằng cách đi ngẫu nhiên từ đích."""
    return list(Puzzle8Problem.shuffled(int(moves)))


FUNCTIONS = {"info": info, "analyze": analyze, "shuffle": shuffle}


def dispatch(request):
    req = json.loads(request)
    return json.dumps(FUNCTIONS[req["fn"]](**req.get("args", {})))

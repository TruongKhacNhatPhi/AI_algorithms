"""Registry of search algorithms shown in the desktop windows."""
from ai_search.algorithms.astar import AStar
from ai_search.algorithms.bfs import BFS
from ai_search.algorithms.dfs import DFS
from ai_search.algorithms.dls import DLS
from ai_search.algorithms.greedy import Greedy
from ai_search.algorithms.ids import IDS
from ai_search.algorithms.local_search import HillClimbing, SimulatedAnnealing
from ai_search.algorithms.rbfs import RBFS
from ai_search.algorithms.ucs import UCS
from desktop.core.theme import (
    ASTAR_ACCENT, ASTAR_SOFT, DFS_ACCENT, DFS_SOFT, DLS_ACCENT, DLS_SOFT,
    GREEDY_ACCENT, GREEDY_SOFT, HC_ACCENT, HC_SOFT, IDS_ACCENT, IDS_SOFT,
    PRIMARY, PRIMARY_SOFT, RBFS_ACCENT, RBFS_SOFT, SA_ACCENT, SA_SOFT,
    UCS_ACCENT, UCS_SOFT,
)

ALGORITHMS = {
    "BFS": {
        "id": "BFS", "name": "Breadth-First Search", "short": "BFS",
        "category": "Uninformed", "structure": "Queue (FIFO)",
        "badge": "BFS · Optimal Step Count",
        "accent": PRIMARY, "soft": PRIMARY_SOFT, "run": BFS,
    },
    "DFS": {
        "id": "DFS", "name": "Depth-First Search", "short": "DFS",
        "category": "Uninformed", "structure": "Stack (LIFO)",
        "badge": "DFS · Depth-First Traversal",
        "accent": DFS_ACCENT, "soft": DFS_SOFT, "run": DFS,
    },
    "UCS": {
        "id": "UCS", "name": "Uniform Cost Search", "short": "UCS",
        "category": "Uninformed", "structure": "Priority Queue",
        "badge": "UCS · Lowest Path Cost",
        "accent": UCS_ACCENT, "soft": UCS_SOFT, "run": UCS,
    },
    "DLS": {
        "id": "DLS", "name": "Depth-Limited Search", "short": "DLS",
        "category": "Uninformed", "structure": "Stack (Limited)",
        "badge": "DLS · Depth-Limited Search",
        "accent": DLS_ACCENT, "soft": DLS_SOFT, "run": DLS,
    },
    "IDS": {
        "id": "IDS", "name": "Iterative Deepening Search", "short": "IDS",
        "category": "Uninformed", "structure": "Iterative Stack",
        "badge": "IDS · Iterative Deepening",
        "accent": IDS_ACCENT, "soft": IDS_SOFT, "run": IDS,
    },
    "Greedy": {
        "id": "Greedy", "name": "Greedy Best-First Search", "short": "Greedy",
        "category": "Informed", "structure": "Priority Queue (h)",
        "badge": "Greedy · Heuristic h(n)",
        "accent": GREEDY_ACCENT, "soft": GREEDY_SOFT, "run": Greedy,
    },
    "A*": {
        "id": "A*", "name": "A* Search", "short": "A*",
        "category": "Informed", "structure": "Priority Queue (g+h)",
        "badge": "A* · Optimal f(n) = g + h",
        "accent": ASTAR_ACCENT, "soft": ASTAR_SOFT, "run": AStar,
    },
    "RBFS": {
        "id": "RBFS", "name": "Recursive Best-First Search", "short": "RBFS",
        "category": "Informed", "structure": "Recursive f-limit",
        "badge": "RBFS · Linear Memory f(n)",
        "accent": RBFS_ACCENT, "soft": RBFS_SOFT, "run": RBFS,
    },
    "HC": {
        "id": "HC", "name": "Hill Climbing", "short": "HC",
        "category": "Local search", "structure": "Single state (best neighbor)",
        "badge": "HC · Local Search",
        "accent": HC_ACCENT, "soft": HC_SOFT, "run": HillClimbing,
    },
    "SA": {
        "id": "SA", "name": "Simulated Annealing", "short": "SA",
        "category": "Local search", "structure": "Single state + temperature",
        "badge": "SA · Random Moves, Cooling T",
        "accent": SA_ACCENT, "soft": SA_SOFT, "run": SimulatedAnnealing,
    },
}


def compute_path_cost(problem, res):
    if not res or not res["found"]:
        return None
    if res.get("cost") is not None:
        return res["cost"]
    path, actions = res["path"], res["actions"]
    cost_fn = getattr(problem, "step_cost", lambda s, a, ns: 1)
    return sum(cost_fn(path[i], actions[i], path[i + 1]) for i in range(len(actions)))

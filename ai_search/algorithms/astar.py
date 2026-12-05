import heapq
import time


class Node:
    def __init__(self, state, parent=None, action=None, depth=0, g=0, h=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.depth = depth
        self.g = g
        self.h = h


def solution(node):
    path, actions = [], []
    curr = node
    while curr is not None:
        path.append(curr.state)
        if curr.action is not None:
            actions.append(curr.action)
        curr = curr.parent
    path.reverse()
    actions.reverse()
    return path, actions


def AStar(problem, start, max_expand=300000):
    t0 = time.perf_counter()
    h_fn = getattr(problem, "heuristic", lambda s: 0)
    step_cost_fn = getattr(problem, "step_cost", lambda s, a, ns: 1)

    h0 = h_fn(start)
    start_node = Node(start, depth=0, g=0, h=h0)
    trace = []
    generated = 1
    max_frontier = 1
    goal_node = None
    aborted = False

    counter = 0
    frontier = [(h0, counter, start_node)]
    best_g = {start: 0}
    explored = set()

    while frontier:
        f, _, node = heapq.heappop(frontier)
        st = node.state

        if st in explored or node.g > best_g.get(st, float("inf")):
            continue

        explored.add(st)
        trace.append({
            "state": st,
            "action": node.action,
            "depth": node.depth,
            "g": node.g,
            "h": node.h,
            "f": f,
            "frontier_size": len(frontier),
            "explored_size": len(explored),
        })

        if problem.is_goal(st):
            goal_node = node
            break

        if len(trace) >= max_expand:
            aborted = True
            break

        for action in problem.actions(st):
            ns = problem.result(st, action)
            if ns in explored:
                continue
            ng = node.g + step_cost_fn(st, action, ns)
            if ng < best_g.get(ns, float("inf")):
                best_g[ns] = ng
                nh = h_fn(ns)
                generated += 1
                counter += 1
                child = Node(ns, parent=node, action=action, depth=node.depth + 1, g=ng, h=nh)
                heapq.heappush(frontier, (ng + nh, counter, child))

        max_frontier = max(max_frontier, len(frontier))

    path, actions = solution(goal_node) if goal_node else ([], [])
    return {
        "found": goal_node is not None,
        "aborted": aborted,
        "path": path,
        "actions": actions,
        "trace": trace,
        "expanded": len(trace),
        "generated": generated,
        "max_frontier": max_frontier,
        "cost": goal_node.g if goal_node else None,
        "ms": (time.perf_counter() - t0) * 1000.0,
    }

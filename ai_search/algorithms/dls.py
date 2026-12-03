import time


class Node:
    def __init__(self, state, parent=None, action=None, depth=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.depth = depth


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


def DLS(problem, start, limit=4, max_expand=300000):
    t0 = time.perf_counter()
    start_node = Node(start, depth=0)
    trace = []
    generated = 1
    max_frontier = 1
    goal_node = None
    cutoff = False
    aborted = False

    if problem.is_goal(start):
        goal_node = start_node
    elif limit <= 0:
        cutoff = True
        trace.append({
            "state": start,
            "action": None,
            "depth": 0,
            "frontier_size": 0,
            "explored_size": 1,
            "cutoff": True,
        })
    else:
        frontier = [start_node]
        best_depth = {start: 0}

        while frontier:
            node = frontier.pop()
            st = node.state
            d = node.depth

            if d > best_depth.get(st, float("inf")):
                continue

            is_cut = (d >= limit)
            if is_cut:
                cutoff = True

            trace.append({
                "state": st,
                "action": node.action,
                "depth": d,
                "frontier_size": len(frontier),
                "explored_size": len(best_depth),
                "cutoff": is_cut,
            })

            if len(trace) >= max_expand:
                aborted = True
                break

            if is_cut:
                continue

            found_goal = False
            for action in problem.actions(st):
                ns = problem.result(st, action)
                nd = d + 1
                if nd < best_depth.get(ns, float("inf")):
                    best_depth[ns] = nd
                    generated += 1
                    child = Node(ns, parent=node, action=action, depth=nd)
                    if problem.is_goal(ns):
                        goal_node = child
                        found_goal = True
                        break
                    frontier.append(child)

            if found_goal:
                break
            max_frontier = max(max_frontier, len(frontier))

    path, actions = solution(goal_node) if goal_node else ([], [])
    return {
        "found": goal_node is not None,
        "cutoff": cutoff and goal_node is None,
        "aborted": aborted,
        "limit": limit,
        "path": path,
        "actions": actions,
        "trace": trace,
        "expanded": len(trace),
        "generated": generated,
        "max_frontier": max_frontier,
        "ms": (time.perf_counter() - t0) * 1000.0,
    }

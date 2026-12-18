import time

from ai_search.algorithms.hand_trace import DETAIL_LIMIT, attach, stack_view, view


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


def DLS(problem, start, limit=4, max_expand=300000, record=False, detail_limit=DETAIL_LIMIT):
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
        if record and detail_limit > 0:
            attach(trace[-1], [], [], 0)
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
            entry = trace[-1]
            detail = record and len(trace) <= detail_limit

            def frontier_view():
                return stack_view(
                    frontier,
                    lambda n: n.depth == best_depth.get(n.state),
                    lambda n: view(n.state, n.action, n.depth),
                )

            if len(trace) >= max_expand:
                aborted = True
                break

            if is_cut:
                if detail:
                    attach(entry, [], *frontier_view())
                continue

            children = [] if detail else None
            found_goal = False
            for action in problem.actions(st):
                ns = problem.result(st, action)
                nd = d + 1
                old_depth = best_depth.get(ns)
                if nd < (float("inf") if old_depth is None else old_depth):
                    best_depth[ns] = nd
                    generated += 1
                    child = Node(ns, parent=node, action=action, depth=nd)
                    if problem.is_goal(ns):
                        goal_node = child
                        found_goal = True
                        if detail:
                            children.append(view(ns, action, nd, "goal"))
                        break
                    frontier.append(child)
                    if detail:
                        children.append(view(ns, action, nd, "added" if old_depth is None else "updated"))
                elif detail:
                    children.append(view(ns, action, nd, "worse"))

            if detail:
                attach(entry, children, *frontier_view())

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

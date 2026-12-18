import heapq
import time

from ai_search.algorithms.hand_trace import DETAIL_LIMIT, attach, heap_view, view


class Node:
    def __init__(self, state, parent=None, action=None, depth=0, cost=0, h=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.depth = depth
        self.cost = cost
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


def Greedy(problem, start, max_expand=300000, record=False, detail_limit=DETAIL_LIMIT):
    t0 = time.perf_counter()
    h_fn = getattr(problem, "heuristic", lambda s: 0)
    step_cost_fn = getattr(problem, "step_cost", lambda s, a, ns: 1)

    h0 = h_fn(start)
    start_node = Node(start, depth=0, cost=0, h=h0)
    trace = []
    generated = 1
    max_frontier = 1
    goal_node = None
    aborted = False

    counter = 0
    frontier = [(h0, counter, start_node)]
    in_frontier = {start}
    explored = set()

    while frontier:
        _, _, node = heapq.heappop(frontier)
        st = node.state
        in_frontier.discard(st)

        if st in explored:
            continue

        explored.add(st)
        trace.append({
            "state": st,
            "action": node.action,
            "depth": node.depth,
            "h": node.h,
            "frontier_size": len(frontier),
            "explored_size": len(explored),
        })
        entry = trace[-1]
        detail = record and len(trace) <= detail_limit

        def frontier_view():
            return heap_view(
                frontier,
                lambda e: e[2].state not in explored,
                lambda e: view(e[2].state, e[2].action, e[2].depth, h=e[2].h),
            )

        if problem.is_goal(st):
            goal_node = node
            if detail:
                entry["is_goal"] = True
                attach(entry, [], *frontier_view())
            break
        children = [] if detail else None

        if len(trace) >= max_expand:
            aborted = True
            break

        for action in problem.actions(st):
            ns = problem.result(st, action)
            if ns in explored or ns in in_frontier:
                if detail:
                    why = "explored" if ns in explored else "frontier"
                    children.append(view(ns, action, node.depth + 1, why, h=h_fn(ns)))
                continue
            generated += 1
            counter += 1
            nh = h_fn(ns)
            ncost = node.cost + step_cost_fn(st, action, ns)
            child = Node(ns, parent=node, action=action, depth=node.depth + 1, cost=ncost, h=nh)
            heapq.heappush(frontier, (nh, counter, child))
            in_frontier.add(ns)
            if detail:
                children.append(view(ns, action, child.depth, "added", h=nh))

        if detail:
            attach(entry, children, *frontier_view())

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
        "cost": goal_node.cost if goal_node else None,
        "ms": (time.perf_counter() - t0) * 1000.0,
    }

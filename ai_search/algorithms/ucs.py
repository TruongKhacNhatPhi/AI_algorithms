import heapq
import time

from ai_search.algorithms.hand_trace import DETAIL_LIMIT, attach, heap_view, view


class Node:
    def __init__(self, state, parent=None, action=None, depth=0, cost=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.depth = depth
        self.cost = cost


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


def UCS(problem, start, max_expand=300000, record=False, detail_limit=DETAIL_LIMIT):
    t0 = time.perf_counter()
    start_node = Node(start, depth=0, cost=0)
    trace = []
    generated = 1
    max_frontier = 1
    goal_node = None
    aborted = False

    counter = 0
    frontier = [(0, counter, start_node)]
    best_cost = {start: 0}
    explored = set()
    step_cost_fn = getattr(problem, "step_cost", lambda s, a, ns: 1)

    while frontier:
        cost, _, node = heapq.heappop(frontier)
        st = node.state

        if st in explored or cost > best_cost.get(st, float("inf")):
            continue

        explored.add(st)
        trace.append({
            "state": st,
            "action": node.action,
            "depth": node.depth,
            "cost": cost,
            "frontier_size": len(frontier),
            "explored_size": len(explored),
        })
        entry = trace[-1]
        detail = record and len(trace) <= detail_limit

        def frontier_view():
            return heap_view(
                frontier,
                lambda e: e[2].state not in explored and e[0] == best_cost.get(e[2].state),
                lambda e: view(e[2].state, e[2].action, e[2].depth, g=e[0]),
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
            new_cost = cost + step_cost_fn(st, action, ns)
            if ns in explored:
                if detail:
                    children.append(view(ns, action, node.depth + 1, "explored", g=new_cost))
                continue
            old_cost = best_cost.get(ns)
            if new_cost < (float("inf") if old_cost is None else old_cost):
                if detail:
                    status = "added" if old_cost is None else "updated"
                    children.append(view(ns, action, node.depth + 1, status, g=new_cost))
                best_cost[ns] = new_cost
                generated += 1
                counter += 1
                child = Node(ns, parent=node, action=action, depth=node.depth + 1, cost=new_cost)
                heapq.heappush(frontier, (new_cost, counter, child))
            elif detail:
                children.append(view(ns, action, node.depth + 1, "worse", g=new_cost))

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

"""Recursive Best-First Search (RBFS) — bài Buổi 9.

Chỉ dùng bộ nhớ tuyến tính theo độ sâu. Mỗi node giữ f đã "làm trơn" (backed-up f):
con nhận f = max(g + h, f của cha), và đệ quy với ngưỡng f_limit là f của anh em tốt nhì.
"""
import time


class Node:
    def __init__(self, state, parent=None, action=None, depth=0, g=0, h=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.depth = depth
        self.g = g
        self.h = h
        self.f = g + h


def _solution(node):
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


# Giới hạn số lần mở rộng để giao diện (kể cả bản chạy trong trình duyệt) không bị treo.
def RBFS(problem, start, max_expand=50000, record=False, detail_limit=None):
    t0 = time.perf_counter()
    h_fn = getattr(problem, "heuristic", lambda s: 0)
    cost_fn = getattr(problem, "step_cost", lambda s, a, ns: 1)

    root = Node(start, h=h_fn(start))
    st = {"trace": [], "generated": 1, "max_frontier": 1, "goal": None, "aborted": False}

    def rbfs(node, f_limit):
        if problem.is_goal(node.state):
            st["goal"] = node
            return node, node.f
        if len(st["trace"]) >= max_expand:
            st["aborted"] = True
            return None, float("inf")

        children = []
        for action in problem.actions(node.state):
            ns = problem.result(node.state, action)
            g = node.g + cost_fn(node.state, action, ns)
            child = Node(ns, node, action, node.depth + 1, g, h_fn(ns))
            child.f = max(child.f, node.f)
            children.append(child)

        st["generated"] += len(children)
        st["max_frontier"] = max(st["max_frontier"], len(children))
        st["trace"].append({
            "state": node.state,
            "action": node.action,
            "depth": node.depth,
            "g": node.g,
            "h": node.h,
            "f": node.f,
            "frontier_size": len(children),
            "explored_size": len(st["trace"]) + 1,
        })
        if not children:
            return None, float("inf")

        while True:
            children.sort(key=lambda c: c.f)
            best = children[0]
            # f = ∞ nghĩa là không đi tiếp được (hết giới hạn hoặc ngõ cụt): dừng để tránh lặp vô hạn.
            if best.f > f_limit or best.f == float("inf"):
                return None, best.f
            alternative = children[1].f if len(children) > 1 else float("inf")
            found, best.f = rbfs(best, min(f_limit, alternative))
            if found is not None:
                return found, best.f

    rbfs(root, float("inf"))
    goal = st["goal"]
    path, actions = _solution(goal) if goal else ([], [])
    return {
        "found": goal is not None,
        "aborted": st["aborted"],
        "path": path,
        "actions": actions,
        "trace": st["trace"],
        "expanded": len(st["trace"]),
        "generated": st["generated"],
        "max_frontier": st["max_frontier"],
        "cost": goal.g if goal else None,
        "ms": (time.perf_counter() - t0) * 1000.0,
    }

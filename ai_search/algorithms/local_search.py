"""Hill Climbing và Simulated Annealing — bài Buổi 10.

Đây là tìm kiếm cục bộ: chỉ giữ MỘT trạng thái hiện tại, không có frontier.
Giá trị của trạng thái lấy từ problem.local_value(s) (càng lớn càng tốt).
Lân cận là các trạng thái đổi được sau một hành động (bỏ qua trạng thái không đổi).
"""
import math
import random
import time


def _value(problem, s):
    return problem.local_value(s)


def _neighbors(problem, s):
    out = []
    for action in problem.actions(s):
        ns = problem.result(s, action)
        if ns != s:
            out.append((action, ns))
    return out


def _result(problem, path, actions, trace, found, expanded, generated, t0, note=None):
    return {
        "found": found,
        "aborted": False,
        "note": None if found else note,
        "path": path,
        "actions": actions,
        "trace": trace,
        "expanded": expanded,
        "generated": generated,
        "max_frontier": 1,
        "cost": len(actions) if found else None,
        "ms": (time.perf_counter() - t0) * 1000.0,
    }


def HillClimbing(problem, start, record=False):
    """Leo dốc nhất: luôn chuyển sang lân cận tốt nhất; dừng khi không lân cận nào tốt hơn."""
    t0 = time.perf_counter()
    cur, arrived = start, None
    path, actions, trace = [start], [], []
    expanded = generated = 0

    while not problem.is_goal(cur):
        neighbors = _neighbors(problem, cur)
        expanded += 1
        generated += len(neighbors)
        trace.append({
            "state": cur,
            "action": arrived,
            "depth": len(actions),
            "h": problem.heuristic(cur),
            "frontier_size": len(neighbors),
            "explored_size": expanded,
        })
        if not neighbors:
            break
        best_action, best = max(neighbors, key=lambda p: _value(problem, p[1]))
        if _value(problem, best) <= _value(problem, cur):
            break
        cur, arrived = best, best_action
        actions.append(best_action)
        path.append(cur)

    found = problem.is_goal(cur)
    return _result(problem, path, actions, trace, found, expanded, generated, t0,
                   note="Stuck at local maximum: no neighbor is better than the current state.")


def schedule(t, t0=1.0, alpha=0.995, t_min=0.001):
    """Lịch làm nguội: T = t0 * alpha^t; trả về 0 khi T < t_min (dừng)."""
    temp = t0 * (alpha ** t)
    if temp < t_min:
        return 0
    return temp


def SimulatedAnnealing(problem, start, record=False, seed=24110080, schedule_fn=schedule):
    """Chọn ngẫu nhiên một lân cận; luôn nhận nếu tốt hơn, nếu xấu hơn thì nhận với xác suất exp(Δ/T)."""
    t0 = time.perf_counter()
    rng = random.Random(seed)
    cur, arrived = start, None
    path, actions, trace = [start], [], []
    expanded = generated = 0
    t = 1

    while not problem.is_goal(cur):
        temp = schedule_fn(t)
        if temp == 0:
            break
        neighbors = _neighbors(problem, cur)
        if not neighbors:
            break
        expanded += 1
        generated += len(neighbors)

        action, candidate = rng.choice(neighbors)
        delta = _value(problem, candidate) - _value(problem, cur)
        if delta > 0 or rng.random() < math.exp(delta / temp):
            cur, arrived = candidate, action
            actions.append(action)
            path.append(cur)
            trace.append({
                "state": cur,
                "action": arrived,
                "depth": len(actions),
                "h": problem.heuristic(cur),
                "temp": round(temp, 4),
                "frontier_size": len(neighbors),
                "explored_size": expanded,
            })
        t += 1

    found = problem.is_goal(cur)
    return _result(problem, path, actions, trace, found, expanded, generated, t0,
                   note="Cooled down without reaching the goal.")

import time

from ai_search.algorithms.dls import DLS
from ai_search.algorithms.hand_trace import DETAIL_LIMIT


def IDS(problem, start, max_depth=50, max_expand=300000, record=False, detail_limit=DETAIL_LIMIT):
    t0 = time.perf_counter()
    all_trace = []
    total_generated = 0
    max_frontier = 1
    final_res = None

    for level in range(max_depth + 1):
        remaining = max_expand - len(all_trace)
        if remaining <= 0:
            final_res = {"found": False, "aborted": True, "path": [], "actions": []}
            break

        res = DLS(problem, start, limit=level, max_expand=remaining,
                  record=record, detail_limit=max(0, detail_limit - len(all_trace)))
        for t in res["trace"]:
            entry = dict(t)
            entry["limit"] = level
            all_trace.append(entry)
        total_generated += res["generated"]
        max_frontier = max(max_frontier, res["max_frontier"])

        if res["found"] or not res["cutoff"] or res["aborted"]:
            final_res = res
            break

    if final_res is None:
        final_res = {"found": False, "aborted": True, "path": [], "actions": []}

    return {
        "found": final_res["found"],
        "aborted": final_res.get("aborted", False),
        "path": final_res["path"],
        "actions": final_res["actions"],
        "trace": all_trace,
        "expanded": len(all_trace),
        "generated": total_generated,
        "max_frontier": max_frontier,
        "ms": (time.perf_counter() - t0) * 1000.0,
    }

"""
Ghi lại chi tiết "chạy tay" cho từng node được mở rộng.

Khi gọi thuật toán với record=True, mỗi phần tử trong trace có thêm:
  - children:       các node con sinh ra và trạng thái của chúng
                    (added, updated, goal, explored, frontier, worse)
  - frontier:       frontier sau bước đó, theo đúng thứ tự sẽ được lấy ra
  - frontier_total: số node thật sự còn trong frontier
  - is_goal:        True nếu node đang xét là đích (với thuật toán kiểm tra đích khi mở rộng)

Chỉ ghi cho DETAIL_LIMIT lần mở rộng đầu tiên để dữ liệu không quá lớn.
Mặc định record=False nên giao diện desktop không bị ảnh hưởng.
"""
import heapq

DETAIL_LIMIT = 400
FRONTIER_SHOW = 12


def view(state, action, depth, status=None, **values):
    """Mô tả một node để gửi sang giao diện."""
    d = {"state": state, "action": action, "depth": depth}
    if status is not None:
        d["status"] = status
    d.update({k: v for k, v in values.items() if v is not None})
    return d


def attach(entry, children, frontier, total):
    entry["children"] = children
    entry["frontier"] = frontier
    entry["frontier_total"] = total


def heap_view(heap, is_live, describe, n=FRONTIER_SHOW):
    """n phần tử nhỏ nhất của heap (bỏ các bản ghi cũ đã lỗi thời), và tổng số phần tử còn hiệu lực."""
    live = [e for e in heap if is_live(e)]
    return [describe(e) for e in heapq.nsmallest(n, live)], len(live)


def stack_view(stack, is_live, describe, n=FRONTIER_SHOW):
    """Stack theo thứ tự lấy ra (đỉnh trước)."""
    live = [e for e in reversed(stack) if is_live(e)]
    return [describe(e) for e in live[:n]], len(live)

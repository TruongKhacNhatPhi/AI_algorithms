import random

DELTA = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}
OPPOSITE = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}


class VacuumProblem:
    id = "vacuum"
    name = "Vacuum Cleaner"
    default_start = ("A", "Dirty", "Dirty")

    @staticmethod
    def is_goal(s):
        return s[1] == "Clean" and s[2] == "Clean"

    @staticmethod
    def actions(s):
        return ["Suck", "Left", "Right"]

    @staticmethod
    def result(s, a):
        pos, room_a, room_b = s
        if a == "Left":
            return ("A", room_a, room_b)
        if a == "Right":
            return ("B", room_a, room_b)
        if pos == "A":
            return (pos, "Clean", room_b)
        return (pos, room_a, "Clean")

    @staticmethod
    def step_cost(s, a, ns):
        return 1

    @staticmethod
    def heuristic(s):
        # Each dirty room needs at least one Suck action (admissible).
        return (1 if s[1] == "Dirty" else 0) + (1 if s[2] == "Dirty" else 0)

    @staticmethod
    def local_value(s):
        # Giá trị cho Hill Climbing / Simulated Annealing (theo notebook Buổi 10):
        # -(số phòng bẩn + 1 nếu phòng còn lại đang bẩn so với vị trí robot).
        pos, room_a, room_b = s
        other = room_b if pos == "A" else room_a
        dirty = (room_a == "Dirty") + (room_b == "Dirty")
        return -(dirty + (1 if other == "Dirty" else 0))

    @staticmethod
    def format_start(s):
        return f"Initial state: Robot in Room {s[0]}, Room A: {s[1]}, Room B: {s[2]}"

    @staticmethod
    def format_step(a, i, is_goal):
        suffix = " -> Goal Reached!" if is_goal else ""
        return f"Step {i}: Action [{a}]{suffix}"


class Puzzle8Problem:
    id = "puzzle8"
    name = "8-Puzzle"
    default_start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    @classmethod
    def is_goal(cls, s):
        return s == cls.goal

    @staticmethod
    def actions(s):
        b = s.index(0)
        r, c = divmod(b, 3)
        moves = []
        if r > 0:
            moves.append("Up")
        if r < 2:
            moves.append("Down")
        if c > 0:
            moves.append("Left")
        if c < 2:
            moves.append("Right")
        return moves

    @staticmethod
    def result(s, a):
        b = s.index(0)
        r, c = divmod(b, 3)
        dr, dc = DELTA[a]
        t = (r + dr) * 3 + (c + dc)
        nxt = list(s)
        nxt[b], nxt[t] = nxt[t], 0
        return tuple(nxt)

    @staticmethod
    def step_cost(s, a, ns):
        return 1

    @classmethod
    def local_value(cls, s):
        # Giá trị cho Hill Climbing / Simulated Annealing: -Manhattan distance.
        return -cls.heuristic(s)

    @classmethod
    def heuristic(cls, s):
        dist = 0
        for idx, val in enumerate(s):
            if val == 0:
                continue
            goal_idx = cls.goal.index(val)
            r1, c1 = divmod(idx, 3)
            r2, c2 = divmod(goal_idx, 3)
            dist += abs(r1 - r2) + abs(c1 - c2)
        return dist

    @staticmethod
    def inversions(s):
        arr = [x for x in s if x != 0]
        return sum(1 for i in range(len(arr)) for j in range(i + 1, len(arr)) if arr[i] > arr[j])

    @classmethod
    def is_solvable(cls, s):
        return cls.inversions(s) % 2 == 0

    @classmethod
    def shuffled(cls, moves=20):
        s = cls.goal
        last = None
        for _ in range(moves):
            opts = [a for a in cls.actions(s) if a != OPPOSITE.get(last)]
            a = random.choice(opts)
            s = cls.result(s, a)
            last = a
        return s

    @staticmethod
    def format_start(s):
        return "Initial configuration"

    @staticmethod
    def format_step(a, i, is_goal):
        suffix = " -> Goal Reached!" if is_goal else ""
        return f"Step {i}: Slide [{a}]{suffix}"


PROBLEMS = {
    "vacuum": VacuumProblem,
    "puzzle8": Puzzle8Problem,
}

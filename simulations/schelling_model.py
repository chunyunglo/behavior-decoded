"""Schelling segregation model (1971), rerun for Behavior Decoded.

810 agents on a 30x30 grid, 10% empty cells, each agent is satisfied
when at least 30% of its occupied neighbors are the same type.
Unsatisfied agents move to random empty cells, round by round.

With seed 20261215 this reproduces the posted numbers:
initial same-type neighbors 49.5% (144 unhappy) -> 75.0% after 9 rounds.
"""
import json
import random

random.seed(20261215)
N = 30
EMPTY = 0.10
TOL = 0.30

cells = [(r, c) for r in range(N) for c in range(N)]
grid = [[0] * N for _ in range(N)]
occupied = random.sample(cells, int(N * N * (1 - EMPTY)))
for i, (r, c) in enumerate(occupied):
    grid[r][c] = 1 if i % 2 == 0 else 2


def neighbors(r, c):
    out = []
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            rr, cc = r + dr, c + dc
            if 0 <= rr < N and 0 <= cc < N and grid[rr][cc] != 0:
                out.append(grid[rr][cc])
    return out


def stats():
    sims, unhappy, total = [], 0, 0
    for r in range(N):
        for c in range(N):
            if grid[r][c] == 0:
                continue
            total += 1
            nb = neighbors(r, c)
            if not nb:
                continue
            frac = sum(1 for x in nb if x == grid[r][c]) / len(nb)
            sims.append(frac)
            if frac < TOL:
                unhappy += 1
    return sum(sims) / len(sims), unhappy, total


init_mean, init_unhappy, total = stats()
rounds = 0
for rounds in range(1, 201):
    unhappy_cells, empties = [], []
    for r in range(N):
        for c in range(N):
            if grid[r][c] == 0:
                empties.append((r, c))
            else:
                nb = neighbors(r, c)
                if nb and sum(1 for x in nb if x == grid[r][c]) / len(nb) < TOL:
                    unhappy_cells.append((r, c))
    if not unhappy_cells:
        break
    random.shuffle(unhappy_cells)
    random.shuffle(empties)
    for (r, c), (er, ec) in zip(unhappy_cells, empties):
        grid[er][ec] = grid[r][c]
        grid[r][c] = 0

final_mean, final_unhappy, _ = stats()
print(json.dumps({
    "grid_size": N, "empty_rate": EMPTY, "tolerance": TOL, "agents": total,
    "initial_same_neighbor_pct": round(init_mean * 100, 1),
    "initial_unhappy": init_unhappy,
    "final_same_neighbor_pct": round(final_mean * 100, 1),
    "final_unhappy": final_unhappy,
    "rounds": rounds,
}, ensure_ascii=False, indent=2))

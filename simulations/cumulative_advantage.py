"""Cumulative advantage (Matthew effect) simulation.

100 creators with IDENTICAL quality. 10,000 audience members arrive one by
one and each follows one creator.

- No feedback: choice is uniform (quality only, and quality is equal).
- Feedback: choice probability is proportional to (current followers + 1),
  i.e. people partly follow whoever is already visible.

Question: how much inequality does the feedback loop alone create?
"""
import random
import statistics

CREATORS = 100
AUDIENCE = 10_000
RUNS = 200


def run(feedback: bool, seed: int) -> list[int]:
    rng = random.Random(seed)
    followers = [0] * CREATORS
    for _ in range(AUDIENCE):
        if feedback:
            weights = [f + 1 for f in followers]
            pick = rng.choices(range(CREATORS), weights=weights)[0]
        else:
            pick = rng.randrange(CREATORS)
        followers[pick] += 1
    return sorted(followers, reverse=True)


def gini(values: list[int]) -> float:
    xs = sorted(values)
    n = len(xs)
    total = sum(xs)
    return (2 * sum((i + 1) * x for i, x in enumerate(xs))) / (n * total) - (n + 1) / n


def summarise(feedback: bool) -> dict:
    top1, top10, median, ginis = [], [], [], []
    for seed in range(RUNS):
        dist = run(feedback, seed)
        top1.append(dist[0] / AUDIENCE)
        top10.append(sum(dist[:10]) / AUDIENCE)
        median.append(statistics.median(dist))
        ginis.append(gini(dist))
    return {
        "top1_share": statistics.mean(top1),
        "top10_share": statistics.mean(top10),
        "median_followers": statistics.mean(median),
        "gini": statistics.mean(ginis),
    }


if __name__ == "__main__":
    for label, feedback in [("no feedback", False), ("feedback", True)]:
        s = summarise(feedback)
        print(
            f"{label}: top1={s['top1_share']:.1%} top10={s['top10_share']:.1%} "
            f"median={s['median_followers']:.0f} gini={s['gini']:.2f}"
        )
    # One concrete run for the chart (seed 42)
    print("seed42 feedback top10:", run(True, 42)[:10])
    print("seed42 no-feedback top10:", run(False, 42)[:10])

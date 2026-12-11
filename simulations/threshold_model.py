# Granovetter threshold model: collective behavior tipping point
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
N = 1000

def run(thresholds, seed_frac=0.01):
    active = np.zeros(N, dtype=bool)
    active[:int(N*seed_frac)] = True
    history = [active.mean()]
    for _ in range(100):
        frac = active.mean()
        new = active | (thresholds <= frac)
        if new.sum() == active.sum():
            break
        active = new
        history.append(active.mean())
    return active.mean(), history

# Two populations, same average threshold, different distribution
# A: thresholds uniform 0..0.5 (mean 0.25) -> cascades
# B: thresholds normal mean 0.25 sd 0.05 -> stalls (gap in distribution)
th_a = rng.uniform(0, 0.5, N)
th_b = np.clip(rng.normal(0.25, 0.05, N), 0, 1)
fa, ha = run(th_a)
fb, hb = run(th_b)
print(f"A uniform mean={th_a.mean():.3f} final_active={fa:.1%} steps={len(ha)}")
print(f"B normal  mean={th_b.mean():.3f} final_active={fb:.1%} steps={len(hb)}")

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].hist(th_a, bins=30, alpha=0.7, label='A uniform')
axes[0].hist(th_b, bins=30, alpha=0.7, label='B normal')
axes[0].set_xlabel('threshold'); axes[0].set_ylabel('people'); axes[0].legend()
axes[0].set_title('Same average threshold (0.25)')
axes[1].plot(ha, marker='o', label=f'A -> {fa:.0%}')
axes[1].plot(hb, marker='o', label=f'B -> {fb:.0%}')
axes[1].set_xlabel('step'); axes[1].set_ylabel('fraction active'); axes[1].legend()
axes[1].set_title('Cascade vs stall')
plt.tight_layout()
plt.savefig('/home/hatch/workspace/goals/behavior-decoded-threads/hidden_files/simulations/threshold_model.png', dpi=150)
print('saved')

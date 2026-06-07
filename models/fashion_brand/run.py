"""
Quick sanity-check runner.  Run from the models/ directory:

    python fashion_brand/run.py

Prints a summary table and saves a chart to fashion_brand/output/run.png.
"""

import os
import sys

import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(__file__))
from model import FashionBrandModel

N_STEPS = 100

model = FashionBrandModel(n_consumers=200, grid_size=15, seed=42)

for _ in range(N_STEPS):
    model.step()

df = model.datacollector.get_model_vars_dataframe()

print(df.to_string())

# ── Plot ──────────────────────────────────────────────────────────────────────
os.makedirs(os.path.join(os.path.dirname(__file__), "output"), exist_ok=True)
out_path = os.path.join(os.path.dirname(__file__), "output", "run.png")

fig, axes = plt.subplots(2, 2, figsize=(10, 7))
fig.suptitle("Fashion Brand Lifecycle", fontsize=14)

df["Actual Quality"].plot(ax=axes[0, 0], title="Actual Quality", color="steelblue")
df["Avg Brand Belief"].plot(ax=axes[0, 0], title="Actual Quality vs Avg Belief",
                            color="tomato", linestyle="--")
axes[0, 0].set_ylabel("0 – 1")
axes[0, 0].legend(["Actual quality", "Avg consumer belief"])

df["Price"].plot(ax=axes[0, 1], title="Price", color="goldenrod")
axes[0, 1].set_ylabel("£")

df["Revenue"].plot(ax=axes[1, 0], title="Revenue", color="seagreen")
axes[1, 0].set_ylabel("£")

df["Buyers"].plot(ax=axes[1, 1], title="Buyers per Step", color="mediumpurple")
axes[1, 1].set_ylabel("count")

for ax in axes.flat:
    ax.set_xlabel("Step")

plt.tight_layout()
plt.savefig(out_path, dpi=150)
print(f"\nChart saved to {out_path}")

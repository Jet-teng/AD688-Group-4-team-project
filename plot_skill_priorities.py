from pathlib import Path

import matplotlib.pyplot as plt

skills = ["Project Management", "Tableau", "Power BI", "Microsoft Excel", "Communication"]
mentions = [2, 1, 1, 1, 1]
ratings = [2, 1, 2, 3, 3]
scores = [count / 3 * (3 - rating) / 3 * 100 for count, rating in zip(mentions, ratings)]

output = Path(__file__).resolve().parent / "figures" / "skill_priorities.png"
output.parent.mkdir(exist_ok=True)

fig, ax = plt.subplots(figsize=(9, 4.5), layout="constrained")
bars = ax.barh(skills, scores, color=["#1F5A85", "#1F5A85", "#5D899F", "#B5C4CC", "#B5C4CC"])
ax.invert_yaxis()
ax.bar_label(bars, fmt="%.1f", padding=5)
ax.set_xlim(0, 27)
ax.set_xlabel("Priority score (out of 100)")
ax.spines[["top", "right"]].set_visible(False)
fig.savefig(output, dpi=200)
plt.close(fig)
print(f"Saved {output}")
from pathlib import Path

import matplotlib.pyplot as plt

skills = ["Project Management", "Microsoft Excel", "Power BI", "Tableau", "Communication"]
mentions = [2, 1, 1, 1, 1]
postings_with_skills = 3
ratings = {
    "Jason": [2, 3, 2, 1, 3],
    "Arai": [3, 2, 2, 1, 2],
    "Teng": [3, 2, 2, 2, 3],
}

member_colors = {"Jason": "#245C8A", "Arai": "#087E78", "Teng": "#7546A8"}

output = Path(__file__).resolve().parent / "figures" / "skill_priorities.png"
output.parent.mkdir(exist_ok=True)

fig, axes = plt.subplots(1, 3, figsize=(11, 4.3), sharey=True, layout="constrained")
for ax, (member, self_ratings) in zip(axes, ratings.items()):
    scores = [
        (count / postings_with_skills) * ((3 - rating) / 3) * 100
        for count, rating in zip(mentions, self_ratings)
    ]
    bars = ax.barh(skills, scores, color=member_colors[member])
    ax.bar_label(bars, fmt="%.1f", padding=4)
    ax.set_title(member)
    ax.set_xlim(0, 28)
    ax.set_xticks([0, 10, 20])
    ax.spines[["top", "right"]].set_visible(False)

axes[0].invert_yaxis()
fig.supxlabel("Learning priority score (out of 100)")
fig.savefig(output, dpi=200)
plt.close(fig)

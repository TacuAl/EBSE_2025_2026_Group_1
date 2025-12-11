import numpy as np
import matplotlib.pyplot as plt

scores = [5, 2.5, 3.5, 4, 4.5, 5, 4.5, 5.5, 5, 5, 6, 4, 5.5, 6, 5, 3.5, 4]

w = 0.25  # width of each sub-bar

plt.figure(figsize=(12, 6))

# count frequencies for each score range
counts = {}
for score in np.arange(0, 6.5, 0.5):
    counts[score] = sum(1 for s in scores if s == score)

ranges = sorted(counts.keys())
frequencies = [counts[r] for r in ranges]

plt.bar(ranges, frequencies, width=w)
plt.xlabel("Score")
plt.xticks(ranges, rotation=45)
plt.ylabel("Frequency")
plt.title("Frequency of Scores")
plt.grid(axis='y', linestyle='--', linewidth=0.5, alpha=0.7)
plt.tight_layout()
plt.show()
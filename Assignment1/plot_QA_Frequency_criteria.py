import numpy as np
import matplotlib.pyplot as plt

counts_0  = [0, 1, 1, 5, 1, 3]
counts_05 = [3, 2, 4, 9, 5, 2]
counts_1  = [14, 14, 12, 3, 11, 12]

questions = ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6"]
x = np.arange(len(questions))  # positions for Q1..Q6

w = 0.25  # width of each sub-bar

plt.figure(figsize=(12, 6))

# bars for 0, 0.5, 1 within each Q group
plt.bar(x - w, counts_0,  width=w, label="0")
plt.bar(x,      counts_05, width=w, label="0.5")
plt.bar(x + w, counts_1,  width=w, label="1")

# x-ticks
plt.xticks(x, questions)

plt.ylabel("Count")
plt.title("Counts of 0, 0.5, and 1 per Question")
plt.legend(title="Score")
plt.grid(axis='y', linestyle='--', linewidth=0.5, alpha=0.7)

plt.tight_layout()
plt.show()

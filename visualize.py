print(">>> RUNNING VISUALIZE.PY <<<")

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

OUTPUTS_DIR = Path("outputs")
INPUT_CSV = list(OUTPUTS_DIR.glob("top_complaints_*.csv"))[0]  # get the file automatically

print(f"Loading: {INPUT_CSV}")
df = pd.read_csv(INPUT_CSV)

# df has columns: Complaint Type, count
df = df.set_index("Complaint Type")

plt.figure(figsize=(10, 6))
df["count"].plot(kind="bar")

plt.title("Top 10 Complaint Types")
plt.ylabel("Number of Complaints")
plt.xlabel("Complaint Type")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

output_path = OUTPUTS_DIR / "top_complaints_chart.png"
plt.savefig(output_path)

print(f"Saved chart to: {output_path}")

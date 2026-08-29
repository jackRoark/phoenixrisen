import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# =============================================================================
# CONFIGURATION  (edit these constants only)
# =============================================================================
CSV_PATH = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs.csv"
OUTPUT_DIR = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\plots_hist"

# X-axis column to bucket
XAXIS_BUCKETS = "pct"          # options: "pct" | "start_adx" | "start_atrP"

# Metrics assigned to each axis
YAXIS_LEFT   = "pct_mean"      # bars on left axis
YAXIS_RIGHT1 = "count"         # line on first right axis
YAXIS_RIGHT2 = "winrate"       # line on second right axis

# Binning parameters (adjust according to the chosen XAXIS_BUCKETS)
BIN_START = -0.10
BIN_END   =  2.50
BIN_STEP  =  0.10

# Tick spacing
TICKS_XAXIS       = 0.10
TICKS_YAXIS_LEFT  = 0.20
TICKS_YAXIS_RIGHT = 5          # applied to the count axis
TICKS_YAXIS_RIGHT2 = 10        # applied to the winrate axis (0-100)

# =============================================================================
# DATA LOADING & PREPARATION
# =============================================================================
df = pd.read_csv(CSV_PATH)

# Drop rows missing the column used for bucketing or the return column
df = df.dropna(subset=[XAXIS_BUCKETS, "pct"]).copy()

# Create bin edges and labels
bin_edges = np.arange(BIN_START, BIN_END + BIN_STEP, BIN_STEP)
df["bucket"] = pd.cut(df[XAXIS_BUCKETS], bins=bin_edges, include_lowest=True)

# Aggregate
agg = df.groupby("bucket", observed=False).agg(
    pct_mean=("pct", "mean"),
    count=("pct", "count"),
    winrate=("pct", lambda x: (x > 0).mean() * 100.0)
).reset_index()

# Midpoints for plotting
agg["midpoint"] = agg["bucket"].apply(lambda x: x.mid if pd.notna(x) else np.nan)

# Ensure every bin appears (empty buckets shown with zeros)
full_bins = pd.IntervalIndex.from_breaks(bin_edges, closed="right")
agg = agg.set_index("bucket").reindex(full_bins).reset_index()
agg["bucket"] = agg["index"]
agg["midpoint"] = agg["bucket"].apply(lambda x: x.mid if pd.notna(x) else np.nan)
agg["pct_mean"] = agg["pct_mean"].fillna(0.0)
agg["count"]    = agg["count"].fillna(0).astype(int)
agg["winrate"]  = agg["winrate"].fillna(0.0)

# Drop any residual NaN midpoints (should not occur)
agg = agg.dropna(subset=["midpoint"]).copy()

print("=== BUCKET SUMMARY TABLE ===")
print(agg[["bucket", "midpoint", "pct_mean", "count", "winrate"]].to_string(index=False))

# =============================================================================
# PLOTTING
# =============================================================================
fig, ax1 = plt.subplots(figsize=(14, 7))

# --- Left axis: bars for pct_mean ---
colors = np.where(agg["pct_mean"] < 0, "crimson", "royalblue")
bars = ax1.bar(
    agg["midpoint"],
    agg["pct_mean"],
    width=BIN_STEP * 0.4,
    color=colors,
    edgecolor="black",
    linewidth=0.6,
    align="center",
    label="pct_mean",
    zorder=3
)
ax1.axhline(0, color="black", linewidth=1.0, zorder=2)
min_val = agg["pct_mean"].min()
ax1.set_ylim(bottom=min_val * 1.25 if min_val < 0 else -0.05)
ax1.set_ylabel("pct Mean", color="royalblue", fontweight="bold", fontsize=11)
ax1.tick_params(axis="y", labelcolor="royalblue")
ax1.grid(axis="y", linestyle="--", alpha=0.45, zorder=0)

# --- First right axis: count ---
ax2 = ax1.twinx()
line_count = ax2.plot(
    agg["midpoint"],
    agg["count"],
    color="darkorange",
    marker="o",
    markersize=5,
    linewidth=2.0,
    label="Count",
    zorder=4
)
ax2.set_ylabel("Count", color="darkorange", fontweight="bold", fontsize=11)
ax2.tick_params(axis="y", labelcolor="darkorange")
ax2.set_ylim(bottom=0)

# --- Second right axis: winrate ---
ax3 = ax1.twinx()
# Offset the spine so the two right axes do not overlap
ax3.spines["right"].set_position(("outward", 60))
line_wr = ax3.plot(
    agg["midpoint"],
    agg["winrate"],
    color="seagreen",
    marker="s",
    markersize=4.5,
    linewidth=1.8,
    linestyle="--",
    label="Winrate (%)",
    zorder=5
)
ax3.set_ylabel("Winrate (%)", color="seagreen", fontweight="bold", fontsize=11)
ax3.tick_params(axis="y", labelcolor="seagreen")
ax3.set_ylim(0, 100)

# --- Axis formatting ---
ax1.set_xlabel(
    f"{XAXIS_BUCKETS} Bucket Midpoints "
    f"({BIN_START} to {BIN_END}, step {BIN_STEP})",
    fontsize=11
)
ax1.xaxis.set_major_locator(ticker.MultipleLocator(TICKS_XAXIS))
ax1.yaxis.set_major_locator(ticker.MultipleLocator(TICKS_YAXIS_LEFT))
ax2.yaxis.set_major_locator(ticker.MultipleLocator(TICKS_YAXIS_RIGHT))
ax3.yaxis.set_major_locator(ticker.MultipleLocator(TICKS_YAXIS_RIGHT2))

# Title and legend
title = (
    f"runs.csv – {XAXIS_BUCKETS} buckets  |  "
    f"Left: {YAXIS_LEFT}  |  Right1: {YAXIS_RIGHT1}  |  Right2: {YAXIS_RIGHT2}"
)
plt.title(title, fontsize=12, pad=12)

# Combined legend
handles1, labels1 = ax1.get_legend_handles_labels()
handles2, labels2 = ax2.get_legend_handles_labels()
handles3, labels3 = ax3.get_legend_handles_labels()
ax1.legend(
    handles1 + handles2 + handles3,
    labels1 + labels2 + labels3,
    loc="upper left",
    framealpha=0.92
)

fig.tight_layout()

# =============================================================================
# SAVE & SHOW
# =============================================================================
os.makedirs(OUTPUT_DIR, exist_ok=True)
figure_filename = f"hist_{YAXIS_LEFT}-{XAXIS_BUCKETS}-{YAXIS_RIGHT1}-{YAXIS_RIGHT2}.png"
figure_path = os.path.join(OUTPUT_DIR, figure_filename)
fig.savefig(figure_path, dpi=150, bbox_inches="tight")
print(f"\nFigure saved to: {figure_path}")

plt.show()
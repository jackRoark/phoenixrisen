# for labels zorder, see https://www.perplexity.ai/search/18758e9f-20b0-4cc3-b863-a60e2064499b
import os 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# trying to make this common across all plot files
coin           = "HYPE".upper()
XAXIS_BUCKETS  = "start_atrP" # options: "pct" | "start_atrP" | "start_adx"
bucketNumber   = 8 # 8, 15, 30
pct_newOrOmega = "pct_omega" # "pct_new" or "pct_omega"
INDIC = XAXIS_BUCKETS.replace('start_', '')#.upper() # indicator name text
# BIN_START, BIN_END, BIN_STEP = {# BIN_START, BIN_END not used anymore
#     "pct":        (-0.10, 2.50, 0.10),
#     "start_atrP": (  0.2,  0.6, .05  ),
#     "start_adx":  (   10,   48, 4 ),
# }[XAXIS_BUCKETS]
SHOW_BUCKET_TRADES = None # 1 # 0.425 # Set to the left edge of the desired interval to print every trade that falls inside it.
thisFile = __file__.split("\\")[-1].replace(".py", "")
csvIn_runs    = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\csvs_runs\runs_{coin}.csv"
csvOut_trades = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\csvs_trades\buckets\{thisFile}_{coin}_{INDIC}_{bucketNumber}.csv"
figure_out    = fr"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\plots_hist\{thisFile}_{coin}_{INDIC}_{bucketNumber}__{pct_newOrOmega}.png"

# =============================================================================
# CONFIGURATION  (edit these constants only)
# =============================================================================
# CSV_PATH   = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\runs_MVLLUSDT.csv"
# OUTPUT_DIR = r"D:\_\gitRepos\phoenixRisen\ta\ohlcv\backtesting20\plots_hist"

# X-axis column to bucket
# XAXIS_BUCKETS = "pct" # options: "pct" | "start_adx" | "start_atrP" moved up to top of file for easier editing

# for title var below
YAXIS_LEFT   = "pct_mean" # bars on left axis
YAXIS_RIGHT1 = "count"    # line on first right axis
YAXIS_RIGHT2 = "winrate"  # line on second right axis
YAXIS_RIGHT3 = "pct_sum"  # line on thrid right axis

# Binning parameters (adjust according to the chosen XAXIS_BUCKETS)
# BIN_START =  10  # adx = 10 atrP = 0.2    pct = -0.10
# BIN_END   =  48  # adx = 48 atrP = 0.6    pct =  2.50
# BIN_STEP  =  2   # adx = 2  atrP = 0.025  pct =  0.10

# SHOW_BUCKET_TRADES = 0.425 # Set to the left edge of the desired interval to print every trade that falls inside it. ==> moved up to top of file for easier editing

# Tick spacing
TICKS_YAXIS_LEFT = {"pct":(0.10),"start_adx":(0.2),"start_atrP":(0.25)}[XAXIS_BUCKETS]
# TICKS_XAXIS      = {"pct":(0.10),"start_adx":(2),"start_atrP":(0.1)}[XAXIS_BUCKETS]
# TICKS_XAXIS        = BIN_STEP #* 2
TICKS_YAXIS_RIGHT1 = 10 # 5   # count axis
TICKS_YAXIS_RIGHT2 = 10 # 10  # winrate axis (0-100)
TICKS_YAXIS_RIGHT3 = 5  # 10  # pct_sum axis 

# =============================================================================
# DATA LOADING & PREPARATION
# =============================================================================
df_runs = pd.read_csv(csvIn_runs)
df_runs = df_runs.dropna(subset=[XAXIS_BUCKETS, "pct"]).copy()

# bins vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
## # Clean bin edges – eliminates floating-point artefacts
## bin_edges = np.round(
##     np.arange(BIN_START, BIN_END + BIN_STEP * 0.5, BIN_STEP),
##     decimals=10
## )
## # Bucket the chosen column
## df["bucket"] = pd.cut(df[XAXIS_BUCKETS], bins=bin_edges, include_lowest=True)
# unknown start and end, change step only-------------------------
# https://www.meta.ai/prompt/c5ce7ffc-9061-41a8-9095-3ea919d3f8be
import math
# step = BIN_STEP
col = df_runs[XAXIS_BUCKETS]
# lo = np.floor(col.min() / step) * step   # 0.03 -> 0.025
# hi = np.ceil(col.max() / step) * step    # 0.61 -> 0.625
# binsWithThisStep = np.arange(lo, hi + 1e-9, step)  # 7,9,11,...,67,69
binsWithThisStep = bucketNumber # override         ||||||||||||||||||||   ||||||||||||||||||||   ||||||||||||||||||||           |||
df_runs["bucketsForX"] = pd.cut(col, bins=binsWithThisStep, include_lowest=True)
# bins ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

# Aggregate (observed=False keeps empty categories)
agg = (
    df_runs.groupby("bucketsForX", observed=False)
      .agg(
          pct_mean=(pct_newOrOmega, "mean"),
          pct_sum =(pct_newOrOmega, "sum"),
          count   =(pct_newOrOmega, "count"),
          winrate =(pct_newOrOmega, lambda s: (s > 0).mean() * 100.0)
      )
)

# Force every interval that pd.cut created to appear, filling empties with zeros
cats = df_runs["bucketsForX"].cat.categories
agg = agg.reindex(cats)

# Restore a reliable column name after reindex (name is lost)
agg.index.name = "bucketsForX"
agg = agg.reset_index()

agg["pct_mean"] = agg["pct_mean"].fillna(0.0)
agg["pct_sum"]  = agg["pct_sum"].fillna(0.0)
agg["count"]    = agg["count"].fillna(0).astype(int)
agg["winrate"]  = agg["winrate"].fillna(0.0)

# Numeric mid-points for plotting
agg["midpoint"] = agg["bucketsForX"].apply(lambda iv: iv.mid)

print("=== BUCKET SUMMARY TABLE ===")
print(agg[["bucketsForX", "midpoint", "pct_mean", "pct_sum", "count", "winrate"]].to_string(index=False))

# =============================================================================
# PLOTTING
# =============================================================================
fig, ax1 = plt.subplots(figsize=(14, 7))

# Left axis – bars for pct_mean
colors = np.where(agg["pct_mean"] < 0, "crimson", "royalblue")
ax1.bar(
    agg["midpoint"],
    agg["pct_mean"],
    # width=BIN_STEP * 0.4,
    width=(agg["midpoint"].max() - agg["midpoint"].min()) / len(agg) * 0.4,
    color=colors,
    edgecolor="black",
    linewidth=0.6,
    align="center",
    label="pct_mean",
    zorder=1
)
ax1.axhline(0, color="black", linewidth=1.0, zorder=2)
min_val = agg["pct_mean"].min()
ax1.set_ylim(bottom=min_val * 1.25 if min_val < 0 else -0.05)
ax1.set_ylabel("pct Mean", color="royalblue", fontweight="bold", fontsize=11)
ax1.tick_params(axis="y", labelcolor="royalblue", labelsize=6)


# for BOTH xaxis---------------------------------------------------------------------
count_trades0 =agg["count"].sum()
count_trades = len(df_runs)
count_buckets = len(agg)
var_labelrotation = 90 if count_buckets > 27 else 0
decimalPlaces = "%.2f" if XAXIS_BUCKETS == "start_atrP" else "%.1f"
# xaxis bottom
ax1.tick_params(axis="x", labelrotation=var_labelrotation, labelsize=11)
# xaxis top bucket edges---------------------------------------------
ax_top = ax1.twiny()
bucket_edges = np.r_[
    agg["bucketsForX"].iloc[0].left,
    agg["bucketsForX"].apply(lambda iv: iv.right).to_numpy(),
]
ax_top.set_xlim(ax1.get_xlim())
ax_top.set_xticks(bucket_edges)
ax_top.xaxis.set_major_formatter(ticker.FormatStrFormatter(decimalPlaces))
# xaxis top
ax_top.tick_params(
    axis="x",
    which="major",
    top=True,
    labeltop=True,
    bottom=False,
    labelbottom=False,
    labelsize=11,
    labelrotation=var_labelrotation,
)


# Force exactly two decimal places on the left (pct_mean) axis
ax1.yaxis.set_major_formatter(ticker.FormatStrFormatter('%.2f'))

# both grid lines
ax1.grid(axis="both", linestyle="--", alpha=0.45, zorder=0)


# First right axis – count
ax2 = ax1.twinx()
ax2.plot(
    agg["midpoint"],
    agg["count"],
    color="darkorange",
    marker="o",
    markersize=5,
    linewidth=2.0,
    label="Count",
    zorder=2
)
ax2.set_ylabel("Count", color="darkorange", fontweight="bold", fontsize=11)
ax2.tick_params(axis="y", labelcolor="darkorange")
ax2.set_ylim(bottom=0)
# Second right axis – winrate (spine offset)
ax3 = ax1.twinx()
ax3.spines["right"].set_position(("outward", 60))
ax3.plot(
    agg["midpoint"],
    agg["winrate"],
    color="seagreen",
    marker="",
    markersize=4.5,
    linewidth=1.8,
    linestyle="--",
    label="Winrate (%)",
    zorder=2
)
ax3.set_ylabel("Winrate (%)", color="seagreen", fontweight="bold", fontsize=11)
ax3.tick_params(axis="y", labelcolor="seagreen")
ax3.set_ylim(0, 100)
# Third right axis – pct_sum (spine offset further)
ax4 = ax1.twinx()
ax4.spines["right"].set_position(("outward", 120))
ax4.plot(
    agg["midpoint"],
    agg["pct_sum"],
    color="purple",
    marker="D",
    markersize=4,
    linewidth=1.6,
    linestyle="solid",
    label="pct_sum",
    zorder=2
)
ax4.set_ylabel("pct Sum", color="purple", fontweight="bold", fontsize=11)
ax4.tick_params(axis="y", labelcolor="purple")
# Optional: set a sensible y-limit; adjust or remove as needed
min_sum = agg["pct_sum"].min()
ax4.set_ylim(bottom=min_sum * 1.25 if min_sum < 0 else None)

ax1.set_zorder(1)
ax2.set_zorder(2)
ax3.set_zorder(2)
ax4.set_zorder(2)
ax2.patch.set_visible(False)
ax3.patch.set_visible(False)
ax4.patch.set_visible(False)

ax_labels = ax1.twinx()
ax_labels.set_zorder(10)
ax_labels.patch.set_visible(False)
ax_labels.set_axis_off()

# Value labels on top of each pct_mean bar
for x, y in zip(agg["midpoint"], agg["pct_mean"]):
    # if y == 0:
        # continue # skip empty buckets if desired
    ax_labels.annotate(
        f"{y:.2f}",
        xy=(x, y),
        xytext=(0, 3 if y >= 0 else -3), # 4 points above the bar top
        textcoords="offset points",
        ha="center",
        va="bottom" if y >= 0 else "top",
        fontsize=7,
        color="black",
        fontweight="bold",
        bbox={
            "facecolor": "white",
            "edgecolor": "none",
            "alpha": 0.85,
            "pad": 0.2,
        },
        zorder=4,
        xycoords=ax1.transData,
    )
# Annotate every count marker
for x, y in zip(agg["midpoint"], agg["count"]):
    ax_labels.annotate(
        f"{int(y)}",
        xy=(x, y),
        xytext=(0, 6), # 6 points above the marker
        textcoords="offset points",
        ha="center",
        va="bottom",
        fontsize=7,
        color="darkorange",
        fontweight="bold",
        bbox={
            "facecolor": "white",
            "edgecolor": "none",
            "alpha": 0.85,
            "pad": 0.2,
        },
        zorder=3,
        xycoords=ax2.transData,
    )
# Annotate every win-rate marker
for x, y in zip(agg["midpoint"], agg["winrate"]):
    ax_labels.annotate(
        f"{y:.1f}",
        xy=(x, y),
        xytext=(-20, -6), # 10 points below the marker
        textcoords="offset points",
        ha="center",
        va="top",
        fontsize=7,
        color="seagreen",
        fontweight="bold",
        bbox={
            "facecolor": "white",
            "edgecolor": "none",
            "alpha": 0.85,
            "pad": 0.2,
        },
        zorder=3,
        xycoords=ax3.transData,
    )
# Annotate every pct_sum marker
for x, y in zip(agg["midpoint"], agg["pct_sum"]):
    ax_labels.annotate(
        f"{y:.2f}",
        xy=(x, y),
        xytext=(20, 0), # 10 points below the marker
        textcoords="offset points",
        ha="center",
        va="top",
        fontsize=7,
        color="purple",
        fontweight="bold",
        bbox={
            "facecolor": "white",
            "edgecolor": "none",
            "alpha": 0.85,
            "pad": 0.2,
        },
        zorder=3,
        xycoords=ax4.transData,
    )

title = (
    f"runs_{coin}.csv - {XAXIS_BUCKETS} |  "
    # f"Left: {YAXIS_LEFT}  |  "
    # f"Right1: {YAXIS_RIGHT1}  |  Right2: {YAXIS_RIGHT2}|  Right3: {YAXIS_RIGHT3}"
    # f"Right: {YAXIS_RIGHT1}, {YAXIS_RIGHT2}, {YAXIS_RIGHT3}"  
    f" {coin} {INDIC} - n={count_trades}, buckets::{count_buckets}, {pct_newOrOmega}"
)
ax1.set_xlabel(
    f"{XAXIS_BUCKETS} Bucket Midpoints - {coin} {INDIC} - n={count_trades0}, buckets::{count_buckets}",
    # f"({BIN_START} to {BIN_END}, step {BIN_STEP})",
    fontsize=11
)
plt.title(title, fontsize=12, pad=12)

# other axis ticks
# if TICKS_XAXIS is not None:
#     ax1.xaxis.set_major_locator(ticker.MultipleLocator(TICKS_XAXIS))
ax1.set_xticks(agg["midpoint"])
ax1.xaxis.set_major_formatter(ticker.FormatStrFormatter(decimalPlaces))
if TICKS_YAXIS_LEFT is not None:
    ax1.yaxis.set_major_locator(ticker.MultipleLocator(TICKS_YAXIS_LEFT))
if TICKS_YAXIS_RIGHT1 is not None:
    ax2.yaxis.set_major_locator(ticker.MultipleLocator(TICKS_YAXIS_RIGHT1))
if TICKS_YAXIS_RIGHT2 is not None:
    ax3.yaxis.set_major_locator(ticker.MultipleLocator(TICKS_YAXIS_RIGHT2))
if TICKS_YAXIS_RIGHT3 is not None:
    ax4.yaxis.set_major_locator(ticker.MultipleLocator(TICKS_YAXIS_RIGHT3))

# Combined legend
h1, l1 = ax1.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
h3, l3 = ax3.get_legend_handles_labels()
h4, l4 = ax4.get_legend_handles_labels()
ax1.legend(h1 + h2 + h3 + h4, l1 + l2 + l3 + l4, loc="upper left", framealpha=0.92)

fig.tight_layout()

# ------------------------------------------------------------------------------
# Optional: print every trade that belongs to a nominated bucket
# ------------------------------------------------------------------------------
if SHOW_BUCKET_TRADES is not None:
    target = float(SHOW_BUCKET_TRADES)
    # Locate the interval whose left edge matches the supplied value (float-safe)
    matched = None
    for iv in cats:
        if abs(iv.left - target) < 1e-9:
            matched = iv
            break
    if matched is None:
        print(f"\n[SHOW_BUCKET_TRADES] No bucket starts at {target}. "
              f"Available left edges: {[round(iv.left, 6) for iv in cats]}")
    else:
        mask = df_runs["bucketsForX"] == matched
        trades = df_runs.loc[mask].copy()
        print(f"\n=== TRADES IN BUCKET {matched}  ({len(trades)} rows) ===")
        # Select the most useful columns; extend the list if required
        cols = ["time_start", "time_end", "side",
                "start_adx", "start_atrP", "start_ema200_side",
                "start_ema200_distP", "pct"]
        print(trades[cols].to_string(index=False))
        print("=" * 80)

        # csvOut_trades = f'{OUTPUT_DIR}/trades_{XAXIS_BUCKETS}_{SHOW_BUCKET_TRADES}.csv'
        trades.to_csv(csvOut_trades, index=False)
        print(f"\nsaved csv of trades of bucket {SHOW_BUCKET_TRADES}: {csvOut_trades}")

# plt.show()
fig.savefig(figure_out, dpi=150, bbox_inches="tight")
print(f"fig saved to: {figure_out}")

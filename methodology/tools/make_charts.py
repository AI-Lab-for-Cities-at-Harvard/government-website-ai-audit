#!/usr/bin/env python3
"""Draw the findings figures from aggregate_findings.py output (aggregate data only).

Usage: make_charts.py <agg-dir> <out-dir>
Writes fig1_blocking.png, fig2_steps_access.png, fig3_question_type.png, fig4_content_issues.png,
fig5_models.png, fig6_populations.png.
"""
import csv, json, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AGG, OUT = Path(sys.argv[1]), Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
F = json.loads((AGG / "findings_tables.json").read_text())
OPEN, OFF = "Open web", "Official sites only"
C_OPEN, C_OFF, INK, MUTED = "#2F6DB5", "#E08A2E", "#222222", "#6B6B6B"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#BBBBBB", "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK})
rows = lambda n: list(csv.DictReader(open(AGG / n)))


def bars(ax, groups, series, colors, labels, ymax=85):
    w = 0.38
    for k, (vals, c, lab) in enumerate(zip(series, colors, labels)):
        xs = [i + (k - .5) * w for i in range(len(groups))]
        b = ax.bar(xs, vals, w, color=c, label=lab)
        for x, v in zip(xs, vals): ax.text(x, v + 1, f"{v:.0f}%", ha="center", va="bottom", fontsize=9, color=INK)
    ax.set_xticks(range(len(groups))); ax.set_xticklabels(groups)
    ax.set_ylim(0, ymax); ax.set_ylabel("Steps of a complete answer covered")
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter()); ax.legend(frameon=False, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.04))


def save(fig, name, note):
    fig.text(0.01, 0.01, note, fontsize=7.5, color=MUTED, ha="left", va="bottom")
    fig.tight_layout(rect=(0, 0.05, 1, 1)); fig.savefig(OUT / name, dpi=200); plt.close(fig)


# Figure 1: open web vs official, reachable vs blocked questions
t = F["tool_setup"]
g = [("All questions", "all"), ("Every official source\nreachable", "question_fully_reachable"), ("An official source\nrefused AI tools", "question_has_blocked_source")]
fig, ax = plt.subplots(figsize=(7, 4))
bars(ax, [a for a, _ in g], [[t[k][OPEN]["pct"] for _, k in g], [t[k][OFF]["pct"] for _, k in g]], [C_OPEN, C_OFF], [OPEN, OFF])
fig.suptitle("Blocking AI tools widens the gap between the open web and official sites", x=0.01, ha="left", fontsize=11, color=INK)
save(fig, "fig1_blocking.png", f"First run of each question. n = {t['all'][OPEN]['n']} open-web and {t['all'][OFF]['n']} official-only answers.")

# Figure 2: step-level, by access and setup
s = F["steps_by_access_and_mode"]
fig, ax = plt.subplots(figsize=(6.2, 3.8))
bars(ax, ["Step on a reachable page", "Step on a page that\nrefused AI tools"],
     [[s[f"{OPEN} | Reachable"]["pct"], s[f"{OPEN} | Blocked"]["pct"]], [s[f"{OFF} | Reachable"]["pct"], s[f"{OFF} | Blocked"]["pct"]]],
     [C_OPEN, C_OFF], [OPEN, OFF])
ax.set_ylabel("Share of steps covered (partial = half)")
fig.suptitle("With search, blocked steps are found elsewhere; on official sites, they are lost", x=0.01, ha="left", fontsize=11, color=INK)
save(fig, "fig2_steps_access.png", f"Step-level grades, first run. n = {sum(v['n_step_grades'] for v in s.values())} step grades.")

# Figure 3: life experiences vs single services
q = F["question_type"]
fig, ax = plt.subplots(figsize=(6.2, 3.8))
bars(ax, ["Life experiences\n(cross-department)", "Single-service\nquestions"],
     [[q["Life experience"][OPEN]["pct"], q["Service question"][OPEN]["pct"]], [q["Life experience"][OFF]["pct"], q["Service question"][OFF]["pct"]]],
     [C_OPEN, C_OFF], [OPEN, OFF])
fig.suptitle("Answers fail where residents' needs cross departments", x=0.01, ha="left", fontsize=11, color=INK)
save(fig, "fig3_question_type.png", f"First run. n = {q['Life experience'][OPEN]['n'] + q['Life experience'][OFF]['n']} life-experience and {q['Service question'][OPEN]['n'] + q['Service question'][OFF]['n']} service answers.")

# Figure 4: content problems
ci = sorted(rows("chart_content_issues.csv"), key=lambda r: float(r["pct_of_slots"]))
fig, ax = plt.subplots(figsize=(7, 3.8))
ax.barh([r["issue"] for r in ci], [float(r["pct_of_slots"]) for r in ci], color="#5B8C5A")
for i, r in enumerate(ci): ax.text(float(r["pct_of_slots"]) + 1, i, f"{float(r['pct_of_slots']):.0f}%", va="center", fontsize=9)
ax.set_xlim(0, 75); ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter()); ax.set_xlabel("Share of question topics affected")
fig.suptitle("Content problems the roadmap describes are widespread", x=0.01, ha="left", fontsize=11, color=INK)
save(fig, "fig4_content_issues.png", f"Observed while building the official answer keys. n = {ci[0]['question_slots'] and next(iter(F['content_issues'].values()))['of_slots']} question topics (one question for one government).")

# Figure 5: model slope chart (models with >= 20 paired questions)
m = F["models"]
fig, ax = plt.subplots(figsize=(5.6, 4))
def spread(vals, gap=2.6):  # nudge label positions apart so they don't overlap
    order = sorted(range(len(vals)), key=lambda i: vals[i]); pos = list(vals)
    for a, b in zip(order, order[1:]):
        if pos[b] - pos[a] < gap: pos[b] = pos[a] + gap
    return pos
names = list(m); right = spread([m[n][OFF] for n in names]); left = spread([m[n][OPEN] for n in names])
for i, name in enumerate(names):
    d = m[name]
    ax.plot([0, 1], [d[OPEN], d[OFF]], marker="o", lw=2)
    ax.text(1.04, right[i], f"{name} ({d['paired_slots']}): {d[OFF]:.0f}%", va="center", fontsize=8.5)
    ax.text(-0.04, left[i], f"{d[OPEN]:.0f}%", va="center", ha="right", fontsize=8.5)
ax.set_xticks([0, 1]); ax.set_xticklabels([OPEN, OFF]); ax.set_xlim(-0.3, 2.1); ax.set_ylim(20, 70)
ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter()); ax.set_ylabel("Steps covered, same questions in both setups")
fig.suptitle("Every model loses ground on official sites alone", x=0.01, ha="left", fontsize=11, color=INK)
save(fig, "fig5_models.png", "Paired questions per model in brackets; smaller samples cover fewer governments.")

# Figure 6: populations (descriptive)
p = rows("chart_population.csv"); pops = list(dict.fromkeys(r["population"] for r in p))
val = {(r["population"], r["tool_setup"]): float(r["steps_covered_pct"]) for r in p}
fig, ax = plt.subplots(figsize=(8, 4))
WRAP = {"Latin American cities": "Latin American\ncities", "UK local authorities": "UK local\nauthorities"}
bars(ax, [WRAP.get(x, x.replace(" ", "\n", 1)) for x in pops], [[val[(x, OPEN)] for x in pops], [val[(x, OFF)] for x in pops]], [C_OPEN, C_OFF], [OPEN, OFF])
fig.suptitle("Results by population (descriptive: populations differ in language and structure)", x=0.01, ha="left", fontsize=11, color=INK)
save(fig, "fig6_populations.png", "First run of each question; each bar has at least 60 answers.")
# Figure 7: websites needed vs official-only coverage, cities (unlabelled points)
if (AGG / "chart_websites_vs_official.csv").exists():
    pts = rows("chart_websites_vs_official.csv"); cons = F.get("consolidation", {}).get("rank_correlation_websites_vs_official_only", {})
    fig, ax = plt.subplots(figsize=(6.6, 4))
    for grp, col, mk in (("US cities", C_OPEN, "o"), ("Cities outside the US", C_OFF, "s")):
        g = [r for r in pts if r["group"] == grp]
        rho = cons.get(grp, {}).get("rho")
        ax.scatter([int(r["websites_in_answer"]) for r in g], [float(r["official_only_pct"]) for r in g], s=46, color=col, marker=mk, alpha=.85,
                   label=f"{grp} (rank correlation {rho})" if rho is not None else grp)
    ax.set_xlabel("Separate websites a complete answer relies on"); ax.set_ylabel("Steps covered, official sites only")
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter()); ax.set_ylim(0, 70)
    ax.legend(frameon=False, loc="upper right", fontsize=8.5)
    fig.suptitle("Cities whose answers live on fewer websites answer better on their own", x=0.01, ha="left", fontsize=11, color=INK)
    save(fig, "fig7_websites.png", "Each point is one city government (not identified). First run of each question, all models pooled.")
# Figure 8: three models on the same questions
if (AGG / "chart_three_models.csv").exists() and rows("chart_three_models.csv"):
    tm = rows("chart_three_models.csv")
    fig, ax = plt.subplots(figsize=(7, 4))
    bars(ax, [r["model"] for r in tm], [[float(r["open_web_pct"]) for r in tm], [float(r["official_only_pct"]) for r in tm]], [C_OPEN, C_OFF], [OPEN, OFF])
    fig.suptitle("Three models, same questions: the size of the gap depends on the model", x=0.01, ha="left", fontsize=11, color=INK)
    save(fig, "fig8_three_models.png", f"Same {tm[0]['n_questions']} questions answered by each model in both setups (first run).")
print("figures written to", OUT)

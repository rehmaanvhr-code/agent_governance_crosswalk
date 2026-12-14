"""Compare what five governance sources say about AI agents and list the
controls that apply to a described agent.

Usage:
    python agent_crosswalk.py                 runs every case in cases/
    python agent_crosswalk.py cases/payments_dispute_agent.json
"""

import json
import os
import sys

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data", "frameworks.json")
OUT = os.path.join(HERE, "outputs")

LEVEL_SCORE = {"agent specific": 2, "general": 1, "silent": 0}


def load_spec(path=DATA):
    with open(path) as f:
        return json.load(f)


def coverage_matrix(spec):
    rows = {}
    for control in spec["controls"]:
        rows[control["id"]] = {fw: LEVEL_SCORE[entry["level"]]
                               for fw, entry in control["map"].items()}
    matrix = pd.DataFrame(rows).T
    return matrix[list(spec["frameworks"].keys())]


def gap_table(spec, matrix):
    names = {c["id"]: c["name"] for c in spec["controls"]}
    rows = []
    for control_id, row in matrix.iterrows():
        rows.append({
            "control": names[control_id],
            "agent_specific_sources": int((row == 2).sum()),
            "general_only_sources": int((row == 1).sum()),
            "silent_sources": int((row == 0).sum()),
            "binding_law_covers_it": "yes" if row["eu_ai_act"] == 2 else
                                     "in general terms" if row["eu_ai_act"] == 1 else "no",
        })
    table = pd.DataFrame(rows)
    return table.sort_values(["agent_specific_sources", "general_only_sources"])


def control_applies(control, case):
    for trigger in control["triggers"]:
        if trigger == "any":
            return True
        key, val = trigger.split(":")
        if str(case.get(key, False)).lower() == val:
            return True
    return False


def controls_for_case(case, spec):
    rows = []
    for control in spec["controls"]:
        if not control_applies(control, case):
            continue
        for fw, entry in control["map"].items():
            if entry["level"] == "silent":
                continue
            rows.append({
                "control_id": control["id"],
                "control": control["name"],
                "source": spec["frameworks"][fw]["name"],
                "level": entry["level"],
                "reference": entry["ref"],
                "what_it_says": entry["text"],
            })
    return pd.DataFrame(rows)


def plot_heatmap(spec, matrix, path):
    labels = ["Singapore MGF", "Australia AISI", "OWASP Agentic", "NIST initiative", "EU AI Act"]
    names = {c["id"]: c["name"] for c in spec["controls"]}
    fig, ax = plt.subplots(figsize=(8, 7))
    ax.imshow(matrix.values, cmap="Greens", vmin=0, vmax=2)
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=30, ha="right")
    ax.set_yticks(range(len(matrix)))
    ax.set_yticklabels([names[i] for i in matrix.index])
    words = {2: "specific", 1: "general", 0: "silent"}
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            v = int(matrix.values[i, j])
            ax.text(j, i, words[v], ha="center", va="center", fontsize=8,
                    color="white" if v == 2 else "black")
    ax.set_title("How each source treats twelve agent controls")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def write_case_report(case, table, path):
    lines = ["# Controls for agent: %s" % case["name"], "", case.get("description", ""), ""]
    flags = [k for k in ["delegates", "memory", "multi_agent", "user_facing",
                         "third_party_tools", "acts_externally", "spends_money"] if case.get(k)]
    lines.append("Attributes: " + ", ".join(flags))
    lines.append("")
    for control, group in table.groupby("control", sort=False):
        lines.append("## " + control)
        lines.append("")
        for _, r in group.iterrows():
            lines.append("%s (%s, %s): %s" % (r["source"], r["level"], r["reference"], r["what_it_says"]))
            lines.append("")
    with open(path, "w") as f:
        f.write("\n".join(lines))


def main(args):
    spec = load_spec()
    os.makedirs(OUT, exist_ok=True)
    matrix = coverage_matrix(spec)
    plot_heatmap(spec, matrix, os.path.join(OUT, "coverage_heatmap.png"))
    gaps = gap_table(spec, matrix)
    gaps.to_csv(os.path.join(OUT, "gap_table.csv"), index=False)
    print("controls with agent specific coverage, by source:")
    for fw, n in (matrix == 2).sum().items():
        print("  " + fw.ljust(24) + str(n) + " of " + str(len(matrix)))
    print("controls the EU AI Act does not reach at all:",
          int((matrix["eu_ai_act"] == 0).sum()))

    if args:
        paths = args
    else:
        case_dir = os.path.join(HERE, "cases")
        paths = sorted(os.path.join(case_dir, p) for p in os.listdir(case_dir) if p.endswith(".json"))
    for p in paths:
        with open(p) as f:
            case = json.load(f)
        table = controls_for_case(case, spec)
        table.to_csv(os.path.join(OUT, "controls_%s.csv" % case["name"]), index=False)
        write_case_report(case, table, os.path.join(OUT, "controls_%s.md" % case["name"]))
        print("case %s: %d controls apply, %d source references"
              % (case["name"], table["control_id"].nunique(), len(table)))


if __name__ == "__main__":
    main(sys.argv[1:])

from __future__ import annotations

import csv
import json
import os
from pathlib import Path
from typing import Dict, List, Tuple

import plotly.express as px
import plotly.graph_objects as go
import shutil
from statistics import mean, median


def _read_list(path: Path) -> List[str]:
    if not path.exists():
        return []
    with open(path) as f:
        return [ln.strip() for ln in f if ln.strip()]


def collect_stage_counts(root: Path) -> List[Dict]:
    rows: List[Dict] = []
    for dataset in ("APPS", "HumanEval"):
        ddir = root / dataset
        for stage in ("0","1","2","3","4"):
            p = _read_list(ddir / f"stage_{stage}_passed.txt")
            f = _read_list(ddir / f"stage_{stage}_failed.txt")
            rows.append({
                "dataset": dataset,
                "stage": int(stage),
                "passed": len(p),
                "failed": len(f),
            })
    return rows


def _write_stage_summary_csv(counts: List[Dict], out_dir: Path) -> None:
    """Write consolidated stage counts to CSV in out_dir."""
    out_path = out_dir / "stage_summary.csv"
    with open(out_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["dataset", "stage", "passed", "failed"])
        for r in counts:
            writer.writerow([r["dataset"], r["stage"], r["passed"], r["failed"]])


def _copy_stage_lists(root: Path, out_dir: Path) -> None:
    """Copy per-dataset stage passed/failed lists into out_dir for convenience."""
    for dataset in ("APPS", "HumanEval"):
        for stage in ("0","1","2","3","4"):
            for kind in ("passed", "failed"):
                src = root / dataset / f"stage_{stage}_{kind}.txt"
                if src.exists():
                    dst = out_dir / f"{dataset}_stage_{stage}_{kind}.txt"
                    try:
                        shutil.copyfile(src, dst)
                    except Exception:
                        # Best-effort copy; ignore failures
                        pass


def _load_stage_outcomes(root: Path) -> Dict[str, Dict[int, Dict[str, set]]]:
    """Return {dataset: {stage: {"passed": set(ids), "failed": set(ids)}}}."""
    outcomes: Dict[str, Dict[int, Dict[str, set]]] = {}
    for dataset in ("APPS", "HumanEval"):
        outcomes[dataset] = {}
        for stage in ("0","1","2","3","4"):
            p = set(_read_list(root / dataset / f"stage_{stage}_passed.txt"))
            f = set(_read_list(root / dataset / f"stage_{stage}_failed.txt"))
            outcomes[dataset][int(stage)] = {"passed": p, "failed": f}
    return outcomes


def _metric_stage(metric: str) -> int | None:
    if metric in ("attempts_solution", "attempts_test_translation", "attempts_test_fix"):
        return 1
    if metric in ("attempts_spec", "attempts_judge"):
        return 2
    if metric == "attempts_verify":
        return 3
    if metric == "attempts_reformat":
        return 4
    return None


def _save_figure(fig, out_dir: Path, base_name: str) -> None:
    html_path = out_dir / f"{base_name}.html"
    fig.write_html(str(html_path))
    # Try writing a static image if kaleido is available
    try:
        fig.write_image(str(out_dir / f"{base_name}.png"))
        fig.write_image(str(out_dir / f"{base_name}.svg"))
    except Exception:
        pass


def _hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def _rgb_to_hex(rgb: Tuple[int, int, int]) -> str:
    return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"


def _interpolate_color(color_light: str, color_dark: str, factor: float) -> str:
    r1, g1, b1 = _hex_to_rgb(color_light)
    r2, g2, b2 = _hex_to_rgb(color_dark)
    r = int(r1 + factor * (r2 - r1))
    g = int(g1 + factor * (g2 - g1))
    b = int(b1 + factor * (b2 - b1))
    return _rgb_to_hex((r, g, b))


def _generate_gradient(light_hex: str, dark_hex: str, num: int) -> List[str]:
    if num <= 1:
        return [dark_hex]
    return [_interpolate_color(light_hex, dark_hex, i / (num - 1)) for i in range(num)]


def _read_attempts(root: Path, dataset: str, prob_id: str) -> Dict[str, int]:
    base = root / dataset / prob_id
    out: Dict[str, int] = {}
    # Stage 1 attempts
    s1 = base / "stage_1" / "stage_readiness.jsonl"
    if s1.exists():
        try:
            data = json.loads(s1.read_text().splitlines()[0])
            out.update({
                "attempts_solution": int(data.get("attempts_solution", 0)),
                "attempts_test_translation": int(data.get("attempts_test_translation", 0)),
                "attempts_test_fix": int(data.get("attempts_test_fix", 0)),
            })
        except Exception:
            pass
    # Stage 2 attempts
    s2 = base / "stage_2" / "adversarial_verdict.jsonl"
    if s2.exists():
        try:
            data = json.loads(s2.read_text().splitlines()[0])
            out.update({
                "attempts_spec": int(data.get("attempts_spec", 0)),
                "attempts_judge": int(data.get("attempts_judge", 0)),
            })
        except Exception:
            pass
    # Stage 3 attempts
    s3 = base / "stage_3" / "verification_readiness.jsonl"
    if s3.exists():
        try:
            data = json.loads(s3.read_text().splitlines()[0])
            out.update({"attempts_verify": int(data.get("attempts", 0))})
        except Exception:
            pass
    # Stage 4 attempts
    s4 = base / "stage_4" / "stage_readiness.jsonl"
    if s4.exists():
        try:
            data = json.loads(s4.read_text().splitlines()[0])
            out.update({"attempts_reformat": int(data.get("attempts_reformat", 0))})
        except Exception:
            pass
    return out


def collect_attempts(root: Path) -> List[Dict]:
    rows: List[Dict] = []
    for dataset in ("APPS", "HumanEval"):
        ddir = root / dataset
        if not ddir.exists():
            continue
        for prob_id in sorted(os.listdir(ddir)):
            pdir = ddir / prob_id
            if not pdir.is_dir():
                continue
            attempts = _read_attempts(root, dataset, prob_id)
            if attempts:
                attempts["dataset"] = dataset
                attempts["problem_id"] = prob_id
                rows.append(attempts)
    return rows


def _attempts_by_stage_rows(attempts_rows: List[Dict], outcomes: Dict[str, Dict[int, Dict[str, set]]]) -> List[Dict]:
    """Transform metric-level attempts into stage-level attempts with clean labels.

    Uses a single representative metric per stage to mirror prior template aesthetics:
      - Stage 1: attempts_solution
      - Stage 2: attempts_spec
      - Stage 3: attempts_verify
      - Stage 4: attempts_reformat
    """
    stage_key = {
        1: "attempts_solution",
        2: "attempts_spec",
        3: "attempts_verify",
        4: "attempts_reformat",
    }
    long_rows: List[Dict] = []
    for r in attempts_rows:
        pid = r.get("problem_id")
        ds = r.get("dataset")
        for stg in (1, 2, 3, 4):
            key = stage_key[stg]
            if key in r:
                val = int(r[key])
                label = f"Stage {stg}"
                outcome = "unknown"
                if stg in outcomes.get(ds, {}):
                    if pid in outcomes[ds][stg].get("passed", set()):
                        outcome = "passed"
                    elif pid in outcomes[ds][stg].get("failed", set()):
                        outcome = "failed"
                long_rows.append({
                    "dataset": ds,
                    "problem_id": pid,
                    "stage": stg,
                    "stage_label": label,
                    "attempts": val,
                    "outcome": outcome,
                })
    return long_rows


def _collect_stage_summary(root: Path, dataset: str) -> Dict[int, Dict[str, object]]:
    """Compute per-stage denominators, pass counts, and attempt distributions for 'passed' items.

    Returns {stage: {"denom": int, "passed": int, "attempts": {attempt_num: count}}}
    Stage mapping for attempts: 1->attempts_solution, 2->attempts_spec, 3->attempts_verify, 4->attempts_reformat.
    Stage 0 has no attempts distribution.
    """
    counts = collect_stage_counts(root)
    dataset_counts = {r["stage"]: {"denom": r["passed"] + r["failed"], "passed": r["passed"]}
                      for r in counts if r["dataset"] == dataset}

    outcomes = _load_stage_outcomes(root).get(dataset, {})
    attempts_rows = [r for r in collect_attempts(root) if r.get("dataset") == dataset]

    stage_to_key = {1: "attempts_solution", 2: "attempts_spec", 3: "attempts_verify", 4: "attempts_reformat"}

    summary: Dict[int, Dict[str, object]] = {}
    for stage in (0, 1, 2, 3, 4):
        denom = int(dataset_counts.get(stage, {}).get("denom", 0))
        passed = int(dataset_counts.get(stage, {}).get("passed", 0))
        attempts_dist: Dict[int, int] = {}
        if stage in (1, 2, 3, 4) and outcomes.get(stage, {}).get("passed"):
            passed_ids = outcomes[stage]["passed"]
            key = stage_to_key.get(stage)
            for row in attempts_rows:
                if row.get("problem_id") in passed_ids and key in row:
                    val = int(row[key])
                    attempts_dist[val] = attempts_dist.get(val, 0) + 1
        summary[stage] = {"denom": denom, "passed": passed, "attempts": attempts_dist}
    return summary


def _stage_names() -> Dict[int, str]:
    return {
        0: "Python Validation",
        1: "Compilation",
        2: "Spec Validation",
        3: "Verification",
        4: "Reformat",
    }


def _plasma_palette(num: int) -> List[str]:
    """Return 'num' colors sampled from Plasma colormap (hard-coded stops)."""
    base = [
        "#0d0887",  # deep purple
        "#7e03a8",  # purple-magenta
        "#cc4778",  # magenta-rose
        "#f89540",  # orange
        "#f0f921",  # yellow
    ]
    if num <= len(base):
        return base[:num]
    # interpolate if more are needed
    colors: List[str] = []
    for i in range(num):
        t = i / max(num - 1, 1)
        idx = t * (len(base) - 1)
        i0 = int(idx)
        i1 = min(i0 + 1, len(base) - 1)
        frac = idx - i0
        colors.append(_interpolate_color(base[i0], base[i1], frac))
    return colors


def _stage_color_pairs() -> Dict[int, Tuple[str, str]]:
    """Return saturated (light, dark) color pairs per stage.

    Requested scheme:
      - Stage 0 (Python Validation): softer blue
      - Stage 1 (Compilation): brown
      - Stage 2 (Spec Validation): orange
      - Stage 3 (Verification): purple
      - Stage 4 (Reformat): green
    """
    pairs: Dict[int, Tuple[str, str]] = {
        0: ("#bbdefb", "#1e88e5"),  # soft blue -> saturated blue
        1: ("#d7ccc8", "#6d4c41"),  # soft brown -> saturated brown
        2: ("#ffe0b2", "#f57c00"),  # soft orange -> saturated orange
        3: ("#e1bee7", "#8e24aa"),  # soft purple -> saturated purple
        4: ("#a5d6a7", "#1b5e20"),  # more solid green (lighter -> very saturated dark green)
    }
    return pairs


def _make_stage_summary_figure(dataset: str, summary: Dict[int, Dict[str, object]]) -> go.Figure:
    names = _stage_names()
    pairs = _stage_color_pairs()
    fig = go.Figure()

    # Build a stacked bar for each stage using attempt gradients among passed items
    for stage in (0, 1, 2, 3, 4):
        denom = int(summary.get(stage, {}).get("denom", 0))
        passed = int(summary.get(stage, {}).get("passed", 0))
        attempts: Dict[int, int] = summary.get(stage, {}).get("attempts", {})  # type: ignore
        label = names.get(stage, f"Stage {stage}")
        label_with_count = f"{label} ({denom})"

        if stage == 0 or not attempts:
            # Single solid bar at absolute count
            fig.add_trace(go.Bar(
                name=f"{label}",
                x=[label_with_count],
                y=[passed],
                marker=dict(color=pairs[stage][1], opacity=0.9),
                showlegend=False,
                hovertemplate=f"<b>{label}</b><br>Passed: {passed}<br>Total: {denom}<extra></extra>",
            ))
            # Top annotation with counts
            fig.add_annotation(x=label_with_count, y=passed + max(1, int(0.03 * max(1, passed))),
                               text=f"<b>{passed}/{denom}</b>", showarrow=False,
                               font=dict(size=13, color="#2c3e50", family="Arial Black"))
            continue

        max_attempt = max(attempts.keys()) if attempts else 1
        colors = _generate_gradient(pairs[stage][0], pairs[stage][1], max_attempt)

        cumulative_height = 0.0
        for attempt_num in sorted(attempts.keys()):
            count = attempts[attempt_num]
            # Absolute count for this attempt bucket
            segment_count = count
            # Darkest at base for smaller attempts
            color_index = max_attempt - attempt_num
            color = colors[color_index] if 0 <= color_index < len(colors) else colors[-1]
            fig.add_trace(go.Bar(
                name=f"{label} (Attempt {attempt_num})",
                x=[label_with_count],
                y=[segment_count],
                marker=dict(color=color, opacity=0.9, line=dict(color="rgba(255,255,255,0.3)", width=1)),
                showlegend=False,
                hovertemplate=f"<b>{label} - Attempt {attempt_num}</b><br>Count: {count}<extra></extra>",
            ))
            cumulative_height += segment_count

        y_top = cumulative_height + max(1, int(0.03 * max(1, cumulative_height)))
        fig.add_annotation(x=label_with_count, y=y_top, text=f"<b>{passed}/{denom}</b>", showarrow=False,
                           font=dict(size=13, color="#2c3e50", family="Arial Black"))

    # Layout styling similar to reference
    fig.update_layout(
        barmode="stack",
        title=dict(text=f"<b>Dafny Translation & Evaluation Summary</b><br>"
                        f"<span style=\"font-size:16px; color:#666\">{dataset}</span>", x=0.5,
                   font=dict(size=20, family="Arial", color="#2c3e50")),
        xaxis=dict(
            title=dict(text="<b>Evaluation Stage (Total in stage)</b>", font=dict(size=14, family="Arial", color="#34495e")),
            tickfont=dict(size=13, family="Arial", color="#2c3e50"),
            showgrid=False,
            showline=True,
            linewidth=2,
            linecolor="#bdc3c7",
        ),
        yaxis=dict(
            title=dict(text="<b>Number of Problems (Passed)</b>", font=dict(size=14, family="Arial", color="#34495e")),
            tickfont=dict(size=12, family="Arial", color="#2c3e50"),
            showgrid=True,
            gridwidth=1,
            gridcolor="rgba(189, 195, 199, 0.3)",
            showline=True,
            linewidth=2,
            linecolor="#bdc3c7",
        ),
        plot_bgcolor="#fafafa",
        paper_bgcolor="white",
        font=dict(family="Arial", color="#2c3e50"),
        margin=dict(l=80, r=40, t=100, b=80),
        width=900,
        height=520,
        showlegend=False,
    )
    return fig


def _make_stage_flow_figure(title: str, inputs: str, steps: str, outputs: str) -> go.Figure:
    """Create a simple flow diagram (Inputs -> Steps -> Outputs) and return a figure.

    Uses annotations+shapes so we can export to SVG via kaleido.
    """
    fig = go.Figure()

    # Layout canvas
    fig.update_layout(
        title=dict(text=f"<b>{title}</b>", x=0.5, font=dict(size=20, family="Arial", color="#2c3e50")),
        xaxis=dict(visible=False, range=[0, 100]),
        yaxis=dict(visible=False, range=[0, 100]),
        plot_bgcolor="#fafafa",
        paper_bgcolor="white",
        width=900,
        height=320,
        margin=dict(l=40, r=40, t=80, b=40),
        showlegend=False,
    )

    # Box positions
    boxes = {
        "inputs": dict(x0=5, x1=30, y0=40, y1=80, fill="#e3f2fd", line="#90caf9"),
        "steps": dict(x0=35, x1=65, y0=25, y1=95, fill="#fff3e0", line="#ffcc80"),
        "outputs": dict(x0=70, x1=95, y0=40, y1=80, fill="#e8f5e9", line="#a5d6a7"),
    }

    # Draw shapes
    for key, box in boxes.items():
        fig.add_shape(
            type="rect",
            x0=box["x0"], y0=box["y0"], x1=box["x1"], y1=box["y1"],
            line=dict(color=box["line"], width=2),
            fillcolor=box["fill"],
        )

    # Add arrows (inputs -> steps -> outputs)
    fig.add_annotation(x=32, y=60, ax=34, ay=60, xref="x", yref="y", axref="x", ayref="y",
                       showarrow=True, arrowhead=3, arrowsize=1, arrowwidth=2, arrowcolor="#7f8c8d")
    fig.add_annotation(x=67, y=60, ax=69, ay=60, xref="x", yref="y", axref="x", ayref="y",
                       showarrow=True, arrowhead=3, arrowsize=1, arrowwidth=2, arrowcolor="#7f8c8d")

    # Text annotations
    fig.add_annotation(x=17.5, y=60, text=f"<b>Inputs</b><br><span style='font-size:12px'>{inputs}</span>",
                       showarrow=False, xanchor="center", yanchor="middle", align="left")
    fig.add_annotation(x=50, y=60, text=f"<b>Steps</b><br><span style='font-size:12px'>{steps}</span>",
                       showarrow=False, xanchor="center", yanchor="middle", align="left")
    fig.add_annotation(x=82.5, y=60, text=f"<b>Outputs</b><br><span style='font-size:12px'>{outputs}</span>",
                       showarrow=False, xanchor="center", yanchor="middle", align="left")

    return fig


def make_stage_flow_svgs(out_dir: Path) -> None:
    """Create 5 SVG flow diagrams (one per stage) in out_dir."""
    # Stage 0
    fig0 = _make_stage_flow_figure(
        "Stage 0 – Validate Python baseline & refine NL",
        inputs="problem.txt, solution.py, tests.py",
        steps=("Run Python tests;\n"
               "Clean NL rewrite (multi-attempt);\n"
               "Equivalence verification (multi-attempt)"),
        outputs=("problem_clean.txt;\n"
                 "stage_readiness.jsonl; other_files/")
    )
    _save_figure(fig0, out_dir, "stage0_flow")

    # Stage 1
    fig1 = _make_stage_flow_figure(
        "Stage 1 – Translate to Dafny & tests, compile, test-loop",
        inputs="stage_0/ problem_clean.txt, solution.py, tests.py",
        steps=("Translate solution to Dafny;\n"
               "Translate tests; compile;\n"
               "Iterate fixes until tests pass (attempts)"),
        outputs=("solution.dfy, tests.dfy, solution_passing.dfy;\n"
                 "stage_readiness.jsonl; meta.json")
    )
    _save_figure(fig1, out_dir, "stage1_flow")

    # Stage 2
    fig2 = _make_stage_flow_figure(
        "Stage 2 – Spec distillation with adversarial judge",
        inputs="stage_1/ solution(.dfy), problem_clean.txt",
        steps=("Generate/Improve specs (attempts);\n"
               "Adversarial judge (attempts);\n"
               "Strict compile + verdict parsing"),
        outputs=("solution_with_specs.dfy;\n"
                 "adversarial_verdict.jsonl; meta.json")
    )
    _save_figure(fig2, out_dir, "stage2_flow")

    # Stage 3
    fig3 = _make_stage_flow_figure(
        "Stage 3 – Iterative verification",
        inputs="stage_2/ solution_with_specs.dfy (or stage_1 passing)",
        steps=("Verify with Dafny;\n"
               "Fix specs/lemmas iteratively (attempts);\n"
               "Strict verifier parsing"),
        outputs=("verified_solution.dfy (on success);\n"
                 "verification_readiness.jsonl")
    )
    _save_figure(fig3, out_dir, "stage3_flow")

    # Stage 4
    fig4 = _make_stage_flow_figure(
        "Stage 4 – Canonical reformat & final checks",
        inputs="stage_3/ verified_solution.dfy (or best prior)",
        steps=("Reformat to canonical sections;\n"
               "Tests-first; build; verify;\n"
               "Final tests again (attempts)"),
        outputs=("reformatted.dfy;\n"
                 "stage_readiness.jsonl; other_files/")
    )
    _save_figure(fig4, out_dir, "stage4_flow")


def make_plots(root: Path, out_dir: Path) -> None:
    out_dir.mkdir(exist_ok=True, parents=True)

    # Stage counts stacked bar
    counts = collect_stage_counts(root)
    # Mirror prior template: per-dataset bars labeled by Stage with darker palette
    pretty_counts = []
    for r in counts:
        pretty_counts.append({
            "dataset": r["dataset"],
            "stage": r["stage"],
            "stage_label": f"Stage {r['stage']}",
            "passed": r["passed"],
            "failed": r["failed"],
            "total": r["passed"] + r["failed"],
            "pass_rate": (r["passed"] / (r["passed"] + r["failed"])) if (r["passed"] + r["failed"]) else 0.0,
        })

    fig_counts = go.Figure()
    color_pass = "#006400"  # dark green
    color_fail = "#8B0000"  # dark red
    for ds in ("APPS", "HumanEval"):
        ds_rows = [r for r in pretty_counts if r["dataset"] == ds]
        x_labels = [r["stage_label"] for r in ds_rows]
        fig_counts.add_trace(go.Bar(
            name=f"{ds} Passed",
            x=x_labels,
            y=[r["passed"] for r in ds_rows],
            marker=dict(color=color_pass, opacity=0.85),
            offsetgroup=ds,
            legendgroup=ds,
            text=[str(r["passed"]) for r in ds_rows],
            textposition="auto",
        ))
        fig_counts.add_trace(go.Bar(
            name=f"{ds} Failed",
            x=x_labels,
            y=[r["failed"] for r in ds_rows],
            marker=dict(color=color_fail, opacity=0.75),
            offsetgroup=ds,
            legendgroup=ds,
            text=[str(r["failed"]) for r in ds_rows],
            textposition="auto",
        ))

    fig_counts.update_layout(
        barmode="stack",
        title=dict(text="Problems passed/failed per stage", x=0.5),
        xaxis=dict(
            title="Stage",
            showline=True,
            linewidth=2,
            linecolor="#bdc3c7",
            categoryorder="array",
            categoryarray=[f"Stage {i}" for i in (0,1,2,3,4)],
        ),
        yaxis=dict(
            title="Number of Problems",
            showgrid=True,
            gridwidth=1,
            gridcolor="rgba(189, 195, 199, 0.3)",
            showline=True,
            linewidth=2,
            linecolor="#bdc3c7",
        ),
        plot_bgcolor="#fafafa",
        paper_bgcolor="white",
        font=dict(family="Arial", color="#2c3e50"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=60, r=40, t=60, b=60),
    )
    _save_figure(fig_counts, out_dir, "stage_counts")

    # Write consolidated CSV and copy stage lists into out_dir
    _write_stage_summary_csv(counts, out_dir)
    _copy_stage_lists(root, out_dir)

    # Pass rate per stage
    rate_rows: List[Dict] = []
    for r in counts:
        total = r["passed"] + r["failed"]
        rate_rows.append({
            "dataset": r["dataset"],
            "stage": r["stage"],
            "pass_rate": (r["passed"] / total) if total else 0.0,
        })
    # Stage-labeled pass rate lines with consistent template
    for r in rate_rows:
        r["stage_label"] = f"Stage {r['stage']}"
    fig_rates = go.Figure()
    color_map = {"APPS": "#1f77b4", "HumanEval": "#ff7f0e"}
    for ds in ("APPS", "HumanEval"):
        ds_rows = [r for r in rate_rows if r["dataset"] == ds]
        fig_rates.add_trace(go.Scatter(
            x=[r["stage_label"] for r in ds_rows],
            y=[r["pass_rate"] * 100.0 for r in ds_rows],
            mode="lines+markers",
            name=ds,
            marker=dict(size=8),
            line=dict(width=3, color=color_map.get(ds, "#333")),
        ))
    fig_rates.update_layout(
        title=dict(text="Pass rate per stage", x=0.5),
        xaxis=dict(title="Stage"),
        yaxis=dict(title="Pass rate (%)", range=[0, 100]),
        plot_bgcolor="#fafafa",
        paper_bgcolor="white",
        font=dict(family="Arial", color="#2c3e50"),
        margin=dict(l=60, r=40, t=60, b=60),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    _save_figure(fig_rates, out_dir, "pass_rates")

    # Attempts distributions per stage
    attempts = collect_attempts(root)
    if attempts:
        # Melt attempts for plotting
        long_rows: List[Dict] = []
        for r in attempts:
            pid = r["problem_id"]
            ds = r["dataset"]
            for k, v in r.items():
                if k in ("problem_id", "dataset"):
                    continue
                stg = _metric_stage(k)
                long_rows.append({
                    "dataset": ds,
                    "problem_id": pid,
                    "stage_metric": k,
                    "stage": stg,
                    "attempts": v,
                })

        # Reconstruct stage-labeled rows to improve aesthetics and mirror template
        stage_rows = _attempts_by_stage_rows(attempts, outcomes=_load_stage_outcomes(root))
        fig_attempts = px.box(
            stage_rows,
            x="stage_label",
            y="attempts",
            color="dataset",
            title="Attempts per stage (by dataset)",
            category_orders={"stage_label": [f"Stage {i}" for i in (1,2,3,4)]},
            color_discrete_map={"APPS": "#1f77b4", "HumanEval": "#ff7f0e"},
        )
        fig_attempts.update_layout(
            plot_bgcolor="#fafafa",
            paper_bgcolor="white",
            font=dict(family="Arial", color="#2c3e50"),
            margin=dict(l=60, r=40, t=60, b=60),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            xaxis_title="Stage",
            yaxis_title="Attempts",
        )
        _save_figure(fig_attempts, out_dir, "attempts_box")

        # Attempts histogram per metric
        fig_hist = px.histogram(
            stage_rows,
            x="attempts",
            color="stage_label",
            facet_row="dataset",
            barmode="overlay",
            title="Attempt count distributions by stage",
            marginal="rug",
            category_orders={"stage_label": [f"Stage {i}" for i in (1,2,3,4)]},
        )
        _save_figure(fig_hist, out_dir, "attempts_hist")

        # Attempts by outcome (passed/failed) per stage
        outcomes = _load_stage_outcomes(root)
        for row in long_rows:
            ds = row["dataset"]
            stg = row.get("stage")
            pid = row["problem_id"]
            if stg is None:
                row["outcome"] = "unknown"
            else:
                passed = pid in outcomes.get(ds, {}).get(stg, {}).get("passed", set())
                failed = pid in outcomes.get(ds, {}).get(stg, {}).get("failed", set())
                row["outcome"] = "passed" if passed else ("failed" if failed else "unknown")

        fig_outcome = px.box(
            stage_rows,
            x="stage_label",
            y="attempts",
            color="outcome",
            facet_row="dataset",
            title="Attempts by outcome per stage",
            category_orders={
                "outcome": ["passed", "failed", "unknown"],
                "stage_label": [f"Stage {i}" for i in (1,2,3,4)],
            },
            color_discrete_map={"passed": "#2E8B57", "failed": "#B22222", "unknown": "#7f7f7f"},
        )
        fig_outcome.update_layout(
            plot_bgcolor="#fafafa",
            paper_bgcolor="white",
            font=dict(family="Arial", color="#2c3e50"),
            margin=dict(l=60, r=40, t=60, b=60),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            xaxis_title="Stage",
            yaxis_title="Attempts",
        )
        _save_figure(fig_outcome, out_dir, "attempts_outcome_box")

        # Aggregate attempt stats to CSV
        agg: Dict[Tuple[str, str], List[int]] = {}
        for row in long_rows:
            key = (row["dataset"], row["stage_metric"])
            agg.setdefault(key, []).append(int(row["attempts"]))
        attempts_csv = out_dir / "attempts_summary.csv"
        with open(attempts_csv, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["dataset", "stage_metric", "count", "mean", "median", "min", "max"])
            for (ds, metric), values in sorted(agg.items()):
                values.sort()
                writer.writerow([
                    ds,
                    metric,
                    len(values),
                    f"{mean(values):.2f}",
                    f"{median(values):.2f}",
                    min(values),
                    max(values),
                ])

    # New: dataset-specific summary plots mirroring reference (gradient by attempts among passed)
    for ds in ("APPS", "HumanEval"):
        summary = _collect_stage_summary(root, ds)
        fig = _make_stage_summary_figure(ds, summary)
        _save_figure(fig, out_dir, f"summary_{ds}")

    # Generate simple stage flow SVGs
    make_stage_flow_svgs(out_dir)


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--te-root", required=True, help="translation_efforts root")
    ap.add_argument("--out", required=True, help="output folder for plots/reports")
    args = ap.parse_args()
    make_plots(Path(args.te_root), Path(args.out))


if __name__ == "__main__":
    main()

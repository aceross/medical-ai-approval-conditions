#!/usr/bin/env python3
"""Generate vector SVG (and optional 300-DPI PNG) figures from reproduced figure-data.json."""

from __future__ import annotations

import argparse
import html
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = ROOT / "outputs/figure-data.json"
DEFAULT_OUT = ROOT / "outputs/figures"

FONT = "Palatino, Baskerville, Georgia, 'Times New Roman', serif"

# Paul Tol (SRON/EPS/TN/09-002, 2021) Muted, Bright, and High-Contrast coordinates
TOL_INDIGO = "#332288"
TOL_HC_BLUE = "#004488"
TOL_BLUE = "#4477AA"
TOL_CYAN = "#88CCEE"
TOL_HC_YELLOW = "#DDAA33"
TOL_SAND = "#DDCC77"
TOL_WINE = "#882255"
TOL_GREY = "#BBBBBB"
TOL_PALE_GREY = "#DDDDDD"
RULE = "#CBD5E1"
WHITE = "#FFFFFF"
DARK = "#0F172A"


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def add_text(
    parts: list[str],
    x: float,
    y: float,
    text: str,
    *,
    size: int | float = 11,
    weight: str = "normal",
    fill: str = DARK,
    anchor: str = "start",
    style: str = "normal",
) -> None:
    parts.append(
        f'  <text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" '
        f'font-weight="{weight}" font-style="{style}" fill="{fill}" text-anchor="{anchor}">{esc(text)}</text>'
    )


def add_line(
    parts: list[str],
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    *,
    stroke: str = RULE,
    width: float = 0.8,
    dash: str = "",
) -> None:
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    parts.append(
        f'  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{stroke}" stroke-width="{width}"{d_attr}/>'
    )


def add_rect(
    parts: list[str],
    x: float,
    y: float,
    w: float,
    h: float,
    *,
    fill: str = WHITE,
    stroke: str = "none",
    stroke_w: float = 0.0,
    rx: float = 0,
) -> None:
    parts.append(
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_w}"/>'
    )


def build_fig1(data: dict) -> str:
    """Build accessible single-panel Figure 1: Evidentiary Correspondence by Workflow Role (n = 130)."""
    W, H = 750, 420
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        f'  <rect x="0" y="0" width="{W}" height="{H}" fill="{WHITE}"/>',
        "  <defs>",
        '    <pattern id="p1Hatch" patternUnits="userSpaceOnUse" width="6" height="6" patternTransform="rotate(45)">',
        f'      <rect width="6" height="6" fill="{TOL_BLUE}"/>',
        '      <line x1="0" y1="0" x2="0" y2="6" stroke="#FFFFFF" stroke-width="1.45"/>',
        "    </pattern>",
        '    <pattern id="p2Hatch" patternUnits="userSpaceOnUse" width="6" height="6" patternTransform="rotate(-45)">',
        f'      <rect width="6" height="6" fill="{TOL_CYAN}"/>',
        f'      <line x1="0" y1="0" x2="0" y2="6" stroke="{TOL_HC_BLUE}" stroke-width="1.35"/>',
        "    </pattern>",
        '    <pattern id="diffStipple" patternUnits="userSpaceOnUse" width="6" height="6">',
        f'      <rect width="6" height="6" fill="{TOL_HC_YELLOW}"/>',
        '      <circle cx="3" cy="3" r="1.2" fill="#222222"/>',
        "    </pattern>",
        '    <pattern id="unassessedHatch" patternUnits="userSpaceOnUse" width="6" height="6" patternTransform="rotate(-45)">',
        '      <rect width="6" height="6" fill="#FFFFFF"/>',
        '      <line x1="0" y1="0" x2="0" y2="6" stroke="#555555" stroke-width="1.4"/>',
        "    </pattern>",
        "  </defs>",
    ]

    INK = "#111827"
    SUB = "#1F2937"
    NAVY = TOL_INDIGO
    TRACK = "#F8FAFC"

    # Two-row 3×2 aligned legend (aligned tiers top, unaligned tiers bottom; >= 3:1 contrast strokes)
    leg_cols = [18.0, 214.0, 468.0]
    leg_rows = [
        (
            11.0,
            22.0,
            [
                ("Direct", NAVY, "#1B1152", 1.1),
                ("Partial P1 (standalone/pred.)", "url(#p1Hatch)", NAVY, 1.1),
                ("Partial P2 (detail omitted)", "url(#p2Hatch)", TOL_HC_BLUE, 1.1),
            ],
        ),
        (
            31.0,
            42.0,
            [
                ("Different proposition", "url(#diffStipple)", "#664400", 1.1),
                ("Insufficient info", TOL_GREY, "#555555", 1.1),
                ("Not assessed", "url(#unassessedHatch)", "#333333", 1.2),
            ],
        ),
    ]
    for y_sw, y_tx, items in leg_rows:
        for lx, (lbl, fill, st, sw) in zip(leg_cols, items):
            add_rect(parts, lx, y_sw, 16, 12.5, fill=fill, stroke=st, stroke_w=sw)
            add_text(parts, lx + 22, y_tx, lbl, size=12.8, fill=INK)
    add_line(parts, 18, 53, 732, 53, stroke="#94A3B8", width=0.95)

    # Column geometry (sized for 6.5 in / 468 pt PDF column: 0.6263 TeX pt/px -> ~8.5 pt vs 10 pt body)
    x_role = 18.0
    x_sub = 278.0
    bar_x = 294.0
    bar_w = 268.0
    bar_h = 19.5
    x_dir = 580.0
    x_aln = 656.0

    add_text(parts, x_role, 73, "Clinical workflow role", size=13.2, weight="bold", fill=SUB)
    add_text(parts, x_sub, 73, "n", size=13.2, weight="bold", fill=SUB, anchor="end")
    add_text(parts, bar_x, 73, "Substantive comparison share (0–100%)", size=13.2, weight="bold", fill=SUB)
    add_text(parts, x_dir, 73, "Direct", size=13.2, weight="bold", fill=SUB)
    add_text(parts, x_aln, 73, "Direct+Part.", size=13.2, weight="bold", fill=SUB)
    add_line(parts, 18, 82, 732, 82, stroke=INK, width=1.2)

    roles_by_key = {r["key"]: r for r in data["roles"]}
    groups = data["groups"]

    ordered_rows = [
        ("1. Input preparation", roles_by_key["input_preparation"], False),
        ("2. Clinical assistance", roles_by_key["clinical_assistance"], True),
        ("3. Output verification", roles_by_key["output_verification"], False),
        ("4. Final decision (assessable)*", roles_by_key["final_decision"], False),
        ("5. User competence (assessable)*", roles_by_key["user_competence"], False),
    ]

    summary_rows = [
        ("Operational safeguards (Roles 1, 3, 4)", groups["operational_safeguards"], True),
        ("All non-core roles (Roles 1, 3–5)", groups["all_non_core"], True),
        ("All substantive comparisons (Total)", groups["total"], True),
    ]

    def draw_row(ry: float, label: str, counts: dict, subst: int, bold: bool) -> None:
        wt = "bold" if bold else "normal"
        add_text(parts, x_role, ry + 14.5, label, size=13.5, weight=wt, fill=INK)
        add_text(parts, x_sub, ry + 14.5, str(subst), size=13.5, weight=wt, fill=INK, anchor="end")

        add_rect(parts, bar_x, ry + 1, bar_w, bar_h, fill=TRACK, stroke="#475569", stroke_w=0.9)
        seg_defs = [
            (counts["direct"], NAVY, "#1B1152", 1.0),
            (counts["partial_p1"], "url(#p1Hatch)", NAVY, 1.0),
            (counts["partial_p2"], "url(#p2Hatch)", TOL_HC_BLUE, 1.0),
            (counts["different_proposition"], "url(#diffStipple)", "#664400", 1.0),
            (counts["insufficient_information"], TOL_GREY, "#555555", 1.0),
            (counts["not_assessed"], "url(#unassessedHatch)", "#333333", 1.1),
        ]
        cur_x = bar_x
        for cnt, fill, st, sw in seg_defs:
            if cnt <= 0 or subst <= 0:
                continue
            seg_w = bar_w * (cnt / subst)
            add_rect(parts, cur_x, ry + 1, seg_w, bar_h, fill=fill, stroke=st, stroke_w=sw)
            cur_x += seg_w

        d_n = counts["direct"]
        a_n = counts["direct"] + counts["partial_p1"] + counts["partial_p2"]
        add_text(parts, x_dir, ry + 14.5, f"{100.0 * d_n / subst:.1f}% ({d_n})", size=13.5, weight="bold" if d_n > 0 else "normal", fill=INK)
        add_text(parts, x_aln, ry + 14.5, f"{100.0 * a_n / subst:.1f}% ({a_n})", size=13.5, weight="bold" if bold else "normal", fill=INK)

    y_top = 91.0
    row_step = 30.5
    y = y_top
    y_bot = y_top + 5 * row_step + 10.5 + 3 * row_step - 9.5
    for tick in (25, 50, 75):
        tx = bar_x + bar_w * (tick / 100.0)
        add_line(parts, tx, y_top, tx, y_bot, stroke="#94A3B8", width=0.8)

    for lbl, r_obj, is_b in ordered_rows:
        c_dict = {
            "direct": r_obj["correspondence"]["direct"],
            "partial_p1": r_obj["partial_p1"],
            "partial_p2": r_obj["partial_p2"],
            "different_proposition": r_obj["correspondence"]["different_proposition"],
            "insufficient_information": r_obj["correspondence"]["insufficient_information"],
            "not_assessed": r_obj["correspondence"]["not_assessed"],
        }
        draw_row(y, lbl, c_dict, r_obj["substantive_comparisons"], is_b)
        y += row_step

    add_line(parts, 18, y + 0.5, 732, y + 0.5, stroke="#475569", width=1.1)
    y += 10.5
    for lbl, g_obj, is_b in summary_rows:
        draw_row(y, lbl, g_obj, g_obj["comparisons_substantive"], is_b)
        y += row_step

    y_ax = y - 1.5
    add_line(parts, bar_x, y_ax, bar_x + bar_w, y_ax, stroke=INK, width=1.15)
    for tick in (0, 25, 50, 75, 100):
        tx = bar_x + bar_w * (tick / 100.0)
        add_line(parts, tx, y_ax, tx, y_ax + 5, stroke=INK, width=1.1)
        add_text(parts, tx, y_ax + 20, f"{tick}%", size=12.8, fill=SUB, anchor="middle")
    add_text(parts, bar_x + bar_w / 2, y_ax + 40, "Share of substantive comparisons (%)", size=12.8, fill=SUB, anchor="middle")
    add_text(parts, 18, y_ax + 63, f"*Excludes 20 sole-reliance authority reservations and 7 bare-licensure clauses ({data['totals']['conditions']} total CMDE clauses).", size=12.4, style="italic", fill=SUB)

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def build_fig_s1(data: dict) -> str:
    """Build Online Supplementary Figure 1: 31-approval chronological micro-macro matrix."""
    W, H = 900, 916
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        f'  <rect x="0" y="0" width="{W}" height="{H}" fill="{WHITE}"/>',
        "  <defs>",
        '    <pattern id="partialHatch" patternUnits="userSpaceOnUse" width="5" height="5" patternTransform="rotate(45)">',
        f'      <rect width="5" height="5" fill="{TOL_CYAN}"/>',
        f'      <line x1="0" y1="0" x2="0" y2="5" stroke="{TOL_INDIGO}" stroke-width="1.25"/>',
        "    </pattern>",
        "  </defs>",
    ]

    F2_INK = "#111827"
    F2_SUB = "#374151"
    F2_MUTED = "#6B7280"
    F2_NAVY = TOL_HC_BLUE
    F2_DIRECT = TOL_INDIGO
    F2_PROSE = TOL_INDIGO
    F2_AMBER_TXT = TOL_WINE
    F2_TRACK = "#E6ECF2"
    F2_BAND = "#F8FAFC"

    corr_style = {
        "direct": ("D", TOL_INDIGO, "#FFFFFF", "none", 0.0),
        "partial": ("P", TOL_CYAN, "#111827", TOL_HC_BLUE, 0.8),
        "different_proposition": ("≠", TOL_SAND, "#111827", "#997700", 0.8),
        "insufficient_information": ("I", TOL_PALE_GREY, "#111827", "#666666", 0.7),
        "not_assessed": ("U", "#FFFFFF", "#222222", "#222222", 1.2),
        "not_applicable": ("NA", "#F7F7F7", "#555555", TOL_GREY, 0.8),
    }

    leg_items = [
        ("direct", "Direct", 78),
        ("partial", "Partial", 82),
        ("different_proposition", "Diff. proposition", 138),
        ("insufficient_information", "Insuff. info", 106),
        ("not_assessed", "Not assessed", 118),
        ("not_applicable", "Non-empirical norm", 162),
    ]
    lx = 20.0
    for key, lbl, step in leg_items:
        gly, bg, fg, st, sw = corr_style[key]
        add_rect(parts, lx, 12, 20, 15, fill=bg, stroke=st, stroke_w=sw, rx=2.5)
        add_text(parts, lx + 10.0, 23.2, gly, size=9.4 if gly == "NA" else 10.2, weight="bold", fill=fg, anchor="middle")
        add_text(parts, lx + 25.0, 23.5, lbl, size=11.0, fill=F2_INK)
        lx += step

    add_text(parts, 20, 44.0, "·  Role absent", size=10.5, fill=F2_SUB)
    add_text(parts, 134, 44.0, "†  United Imaging (n = 6)", size=10.5, fill=F2_SUB)
    add_rect(parts, 326, 34, 14, 11, fill=F2_DIRECT)
    add_text(parts, 345, 44.0, "Direct", size=10.5, fill=F2_SUB)
    add_rect(parts, 404, 34, 14, 11, fill="url(#partialHatch)", stroke=F2_DIRECT, stroke_w=0.6)
    add_text(parts, 423, 44.0, "Partial share in aligned bar", size=10.5, fill=F2_SUB)
    add_line(parts, 20, 54, 880, 54, stroke=RULE, width=0.8)

    x_date = 20.0
    x_model = 78.0
    x_task = 236.0
    role_cx = [418.0, 462.0, 506.0, 550.0, 594.0]
    role_lbls = ["Input", "Assist.", "Verif.", "Decis.", "Comp."]
    role_keys = ["input_preparation", "clinical_assistance", "output_verification", "final_decision", "user_competence"]

    x_frac_r = 656.0
    x_bar = 664.0
    w_bar = 58.0
    x_warn = 740.0
    x_pm = 880.0

    add_text(parts, 506.0, 67.0, "Best role match (condition level)", size=9.6, style="italic", fill=F2_SUB, anchor="middle")
    add_text(parts, 678.0, 67.0, "Comps.", size=9.6, style="italic", fill=F2_SUB, anchor="middle")

    hdr_y = 82.0
    add_text(parts, x_date, hdr_y, "Date", size=10.8, weight="bold", fill=F2_SUB)
    add_text(parts, x_model, hdr_y, "Approved model", size=10.8, weight="bold", fill=F2_SUB)
    add_text(parts, x_task, hdr_y, "Clinical task", size=10.8, weight="bold", fill=F2_SUB)
    for cx, rl in zip(role_cx, role_lbls):
        add_text(parts, cx, hdr_y, rl, size=10.5, weight="bold", fill=F2_SUB, anchor="middle")
    add_text(parts, 678.0, hdr_y, "Aligned", size=10.8, weight="bold", fill=F2_SUB, anchor="middle")
    add_text(parts, x_warn, hdr_y, "Warnings", size=10.8, weight="bold", fill=F2_SUB)
    add_text(parts, x_pm, hdr_y, "Post-mkt", size=10.8, weight="bold", fill=F2_SUB, anchor="end")
    add_line(parts, 20, hdr_y + 7, 880, hdr_y + 7, stroke=F2_INK, width=0.9)

    w_map = {
        "enumerated_in_review": ("Enumerated", F2_NAVY, "bold", "normal"),
        "summarised_in_risk_prose": ("Risk prose", F2_PROSE, "normal", "italic"),
        "incorporated_by_reference_to_ifu": ("Manual only", F2_AMBER_TXT, "normal", "normal"),
    }
    pm_map = {
        "yes_condition_specific": ("Specific", F2_NAVY, "bold"),
        "yes_general_follow_up": ("General", F2_PROSE, "normal"),
        "not_stated": ("—", F2_MUTED, "normal"),
    }

    def draw_aligned_bar(bx: float, by: float, bw: float, bh: float, direct_n: int, partial_n: int, total_n: int) -> None:
        add_rect(parts, bx, by, bw, bh, fill=F2_TRACK)
        add_line(parts, bx, by, bx, by + bh, stroke=F2_INK, width=0.7)
        add_line(parts, bx + bw, by, bx + bw, by + bh, stroke="#64748B", width=0.7)
        if total_n <= 0:
            return
        wd = bw * (direct_n / total_n) if direct_n > 0 else 0.0
        wp = bw * (partial_n / total_n) if partial_n > 0 else 0.0
        if wd > 0:
            add_rect(parts, bx, by, wd, bh, fill=F2_DIRECT)
        if wp > 0:
            if wd > 0:
                sep = 0.8
                add_rect(parts, bx + wd, by, sep, bh, fill=WHITE)
                add_rect(parts, bx + wd + sep, by, max(1.5, wp - sep), bh, fill="url(#partialHatch)", stroke=F2_DIRECT, stroke_w=0.4)
            else:
                add_rect(parts, bx, by, wp, bh, fill="url(#partialHatch)", stroke=F2_DIRECT, stroke_w=0.4)

    def draw_era_block(y: float, title: str, apps: list[dict], era_key: str) -> float:
        add_text(parts, 20, y + 14, title, size=11.2, weight="bold", fill=F2_NAVY)
        y += 20.0
        row_h = 21.6
        e_dir = 0
        e_par = 0
        e_sub = 0
        for idx, app in enumerate(apps):
            if idx % 2 == 1:
                add_rect(parts, 20, y, 860, row_h, fill=F2_BAND)
            add_text(parts, x_date, y + 14.8, app["roster_month"], size=10.5, fill=F2_SUB)
            add_text(parts, x_model, y + 14.8, app["display_model"], size=10.7, weight="bold" if era_key == "2020-2021" else "normal", fill=F2_INK)
            add_text(parts, x_task, y + 14.8, app["clinical_task"], size=10.5, fill=F2_SUB)

            for cx, rk in zip(role_cx, role_keys):
                cell = app["roles"][rk]
                if cell is None:
                    add_text(parts, cx, y + 14.8, "·", size=12.5, fill=F2_MUTED, anchor="middle")
                else:
                    corr = cell["best_correspondence"]
                    gly, bg, fg, st, sw = corr_style[corr]
                    add_rect(parts, cx - 12.5, y + 3.5, 25.0, 14.6, fill=bg, stroke=st, stroke_w=sw, rx=2.5)
                    add_text(parts, cx, y + 14.4, gly, size=9.2 if gly == "NA" else 10.2, weight="bold" if gly != "NA" else "normal", fill=fg, anchor="middle")

            d_n = int(app["direct_comparisons"])
            p_n = int(app["partial_comparisons"])
            s_n = int(app["substantive_comparisons"])
            e_dir += d_n
            e_par += p_n
            e_sub += s_n
            aln_n = d_n + p_n
            add_text(parts, x_frac_r, y + 14.8, f"{aln_n}/{s_n}", size=10.5, weight="bold" if aln_n == s_n else "normal", fill=F2_INK, anchor="end")
            draw_aligned_bar(x_bar, y + 4.8, w_bar, 12.0, d_n, p_n, s_n)

            w_txt, w_col, w_wt, w_sty = w_map[app["warning_disclosure"]]
            add_text(parts, x_warn, y + 14.8, w_txt, size=10.4, weight=w_wt, style=w_sty, fill=w_col)

            pm_txt, pm_col, pm_wt = pm_map[app["post_market_study"]]
            add_text(parts, x_pm, y + 14.8, pm_txt, size=10.4, weight=pm_wt, fill=pm_col, anchor="end")
            y += row_h

        add_line(parts, 20, y + 2, 880, y + 2, stroke=RULE, width=0.7)
        e_aln = e_dir + e_par
        e_pct = 100.0 * e_aln / e_sub
        era_lbl = "2020–2021 era subtotal (n = 6)" if era_key == "2020-2021" else "2022–2025 era subtotal (n = 25)"
        add_text(parts, x_date, y + 17.5, era_lbl, size=10.7, weight="bold", fill=F2_NAVY)
        add_text(parts, 606.5, y + 17.5, f"Era alignment: {e_pct:.1f}%", size=10.4, weight="bold", fill=F2_SUB, anchor="end")
        add_text(parts, x_frac_r, y + 17.5, f"{e_aln}/{e_sub}", size=10.5, weight="bold", fill=F2_NAVY, anchor="end")
        draw_aligned_bar(x_bar, y + 6.0, w_bar, 12.0, e_dir, e_par, e_sub)
        if era_key == "2020-2021":
            add_text(parts, x_warn, y + 17.5, "0/6 manual", size=10.2, weight="bold", fill=F2_NAVY)
            add_text(parts, x_pm, y + 17.5, "5/6 (83%)", size=10.2, weight="bold", fill=F2_NAVY, anchor="end")
        else:
            add_text(parts, x_warn, y + 17.5, "18/25 manual", size=10.2, weight="bold", fill=F2_AMBER_TXT)
            add_text(parts, x_pm, y + 17.5, "0/25 (0%)", size=10.2, weight="bold", fill=F2_SUB, anchor="end")
        y += 24.0
        return y

    era1_apps = [a for a in data["cohort_31_matrix"] if a["era"] == "2020-2021"]
    era2_apps = [a for a in data["cohort_31_matrix"] if a["era"] == "2022-2025"]

    y = 95.0
    y = draw_era_block(y, "2020–2021 APPROVALS (n = 6 CMDE-reviewed)", era1_apps, "2020-2021")
    add_line(parts, 20, y + 3, 880, y + 3, stroke=F2_INK, width=0.8, dash="3,2.5")
    y += 10.0
    y = draw_era_block(y, "2022–2025 APPROVALS (n = 25 CMDE-reviewed)", era2_apps, "2022-2025")

    add_line(parts, 20, y + 2, 880, y + 2, stroke=F2_INK, width=1.0)
    tot_d = data["totals"]["correspondence"]["direct"]
    tot_p = data["totals"]["correspondence"]["partial"]
    tot_s = data["totals"]["substantive_comparisons"]
    tot_pct = 100.0 * (tot_d + tot_p) / tot_s
    add_text(parts, 506.0, y + 15.0, "Comparison-level role share (%)", size=9.6, style="italic", fill=F2_SUB, anchor="middle")
    add_text(parts, x_date, y + 31.0, f"All 31 reviews ({data['totals']['conditions']} clauses; {tot_s} comps., {tot_pct:.1f}% aligned)", size=10.6, weight="bold", fill=F2_INK)

    roles_by_key = {r["key"]: r for r in data["roles"]}
    for cx, rk in zip(role_cx, role_keys):
        r = roles_by_key[rk]
        c = r["correspondence"]
        pct_i = round(100.0 * (c["direct"] + c["partial"]) / r["substantive_comparisons"])
        add_text(parts, cx, y + 31.0, f"{pct_i}%", size=10.3, weight="bold", fill=F2_SUB, anchor="middle")

    add_text(parts, x_frac_r, y + 31.0, f"{tot_d + tot_p}/{tot_s}", size=10.6, weight="bold", fill=F2_INK, anchor="end")
    draw_aligned_bar(x_bar, y + 19.5, w_bar, 12.0, tot_d, tot_p, tot_s)
    add_text(parts, x_warn, y + 31.0, "18/31 (58%)", size=10.2, weight="bold", fill=F2_AMBER_TXT)
    add_text(parts, x_pm, y + 31.0, "5/31 (16%)", size=10.2, weight="bold", fill=F2_SUB, anchor="end")
    add_line(parts, 20, y + 40.0, 880, y + 40.0, stroke=F2_INK, width=0.9)

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def render_figures(data: dict, out_dir: Path, *, no_png: bool = False) -> list[dict[str, str]]:
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = [
        ("fig1-role-substantiation", build_fig1(data)),
        ("fig-s1-cohort-micro-macro-matrix", build_fig_s1(data)),
    ]

    rsvg = None if no_png else shutil.which("rsvg-convert")
    inkscape = None if (no_png or rsvg) else shutil.which("inkscape")

    generated: list[dict[str, str]] = []
    for stem, svg_text in outputs:
        svg_path = out_dir / f"{stem}.svg"
        svg_path.write_text(svg_text, encoding="utf-8")
        entry = {"svg": str(svg_path)}
        cmd: list[str] | None = None
        png_path = out_dir / f"{stem}.png"
        if rsvg:
            cmd = [rsvg, "-d", "300", "-p", "300", "-o", str(png_path), str(svg_path)]
        elif inkscape:
            cmd = [inkscape, str(svg_path), "--export-type=png", "--export-dpi=300", f"--export-filename={png_path}"]
        if cmd is not None:
            try:
                subprocess.run(cmd, check=True)
                entry["png"] = str(png_path)
            except (OSError, subprocess.SubprocessError) as exc:
                png_path.unlink(missing_ok=True)
                print(f"Warning: failed to rasterize {svg_path.name} to PNG ({exc}); SVG kept.", file=sys.stderr)
        generated.append(entry)
    return generated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--no-png", action="store_true", help="Skip PNG rasterization even if rsvg-convert/inkscape is installed")
    args = parser.parse_args(argv)

    data = json.loads(args.data.read_text(encoding="utf-8"))
    generated = render_figures(data, args.out_dir, no_png=args.no_png)
    print(json.dumps({"generated": generated}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

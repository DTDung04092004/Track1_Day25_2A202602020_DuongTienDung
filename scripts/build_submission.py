from __future__ import annotations

import csv
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMP_DEPS = Path(os.environ.get("TEMP", "")) / "codex_day25_deps"
if TEMP_DEPS.exists():
    sys.path.insert(0, str(TEMP_DEPS))

from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


OUTPUT_XLSX = ROOT / "DuongTienDung_Day25_model.xlsx"
OUTPUT_PDF = ROOT / "DuongTienDung_Day25_onepager.pdf"
MANIFEST = ROOT / "deliverables" / "model_data" / "06_submission_manifest.json"

NAVY = "17365D"
BLUE = "D9EAF7"
LIGHT_BLUE = "EAF3F8"
YELLOW = "FFF2CC"
GREY = "E7E6E6"
GREEN = "C6E0B4"
RED = "F4CCCC"
WHITE = "FFFFFF"
TEXT = "1F2937"
GOLD = "F4B183"

THIN = Side(style="thin", color="B7C9D6")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def read_csv(name: str) -> list[dict[str, str]]:
    path = ROOT / "deliverables" / "model_data" / name
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def metric_map(rows: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    return {row["metric"]: row for row in rows}


COST_ROWS = read_csv("03_cost_model.csv")
CHANNEL_ROWS = read_csv("04_channel_fit.csv")
PLAN_ROWS = read_csv("05_90_day_plan.csv")
EVIDENCE_ROWS = read_csv("05_evidence_pack.csv")
COST = {row["item"]: row for row in COST_ROWS}
CHANNEL = metric_map(CHANNEL_ROWS)


def num(row: dict[str, str], key: str = "assumption_value") -> float:
    value = row.get(key, "")
    if not value:
        value = row.get("monthly_cost_usd", "")
    return float(value)


def channel_num(metric: str) -> float:
    return float(CHANNEL[metric]["value"])


def section(ws, row: int, title: str) -> None:
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=5)
    cell = ws.cell(row, 1, title)
    cell.fill = PatternFill("solid", fgColor=NAVY)
    cell.font = Font(name="Arial", size=11, bold=True, color=WHITE)
    cell.alignment = Alignment(vertical="center")
    ws.row_dimensions[row].height = 22


def write_header(ws, row: int, values: list[str]) -> None:
    for col, value in enumerate(values, start=1):
        cell = ws.cell(row, col, value)
        cell.fill = PatternFill("solid", fgColor=NAVY)
        cell.font = Font(name="Arial", size=9, bold=True, color=WHITE)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORDER
    ws.row_dimensions[row].height = 28


def kv(
    ws,
    row: int,
    label: str,
    value,
    unit: str,
    status: str,
    note: str,
    kind: str = "input",
    number_format: str | None = None,
) -> None:
    values = [label, value, unit, status, note]
    for col, item in enumerate(values, start=1):
        cell = ws.cell(row, col, item)
        cell.font = Font(name="Arial", size=9, color=TEXT)
        cell.alignment = Alignment(vertical="top", wrap_text=True)
        cell.border = BORDER
        if col == 2:
            fill = YELLOW if kind == "input" else GREY if kind == "formula" else GREEN
            cell.fill = PatternFill("solid", fgColor=fill)
        elif row % 2 == 0:
            cell.fill = PatternFill("solid", fgColor="F8FAFC")
    if number_format:
        ws.cell(row, 2).number_format = number_format


def setup_sheet(ws, title: str, subtitle: str = "") -> None:
    ws.sheet_view.showGridLines = False
    ws.freeze_panes = "A4"
    ws.merge_cells("A1:E1")
    ws["A1"] = title
    ws["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws["A1"].font = Font(name="Arial", size=16, bold=True, color=WHITE)
    ws["A1"].alignment = Alignment(vertical="center")
    ws.row_dimensions[1].height = 30
    ws.merge_cells("A2:E2")
    ws["A2"] = subtitle
    ws["A2"].font = Font(name="Arial", size=9, italic=True, color="4B5563")
    ws["A2"].alignment = Alignment(wrap_text=True, vertical="center")
    ws.row_dimensions[2].height = 28
    widths = [34, 24, 19, 24, 72]
    for index, width in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(index)].width = width
    ws.auto_filter.ref = "A3:E3"
    write_header(ws, 3, ["Field", "Value", "Unit", "Evidence/Status", "Formula, source or decision note"])


def hyperlink(cell, url: str, label: str | None = None) -> None:
    cell.value = label or url
    cell.hyperlink = url
    cell.style = "Hyperlink"
    cell.font = Font(name="Arial", size=8, color="0563C1", underline="single")
    cell.alignment = Alignment(wrap_text=True, vertical="top")


def build_readme(wb: Workbook) -> None:
    ws = wb.active
    ws.title = "0_README"
    setup_sheet(ws, "AURA — Day 25 Monetization Model", "Only yellow cells are assumptions/decisions; grey cells are formulas; green cells are approved outputs.")
    kv(ws, 4, "Student", "Dương Tiến Dũng", "", "IDENTITY", "Mã học viên 2A202602020", "output")
    kv(ws, 5, "Product", "AURA", "", "PRODUCT_DECISION", "AI-powered Urban Weather Risk Awareness Agent", "output")
    kv(ws, 6, "Price/source lock date", datetime(2026, 8, 27), "date", "PUBLISHED_EXTERNAL", "Re-check vendor prices before commercial contract", "output", "dd/mm/yyyy")
    kv(ws, 7, "FX used", 26000, "VND/USD", "LAB_ASSUMPTION", "Not a bank spot rate", "input", "#,##0")
    kv(ws, 8, "Evidence governance", "Claim → Evidence ID → status → owner/deadline", "", "CONTROL", "See aura_evidence_register.md", "output")
    section(ws, 10, "Workbook map")
    maps = [
        ("1_Cost_Job", "Job volume, five cost categories, direct/full-loaded Cost/Job"),
        ("2_Pricing", "3× floor, proposed price, GM, breakeven and sensitivity"),
        ("3_Value_Metric", "Attribution × Autonomy, Hybrid decision and benchmarks"),
        ("4_Channel_Fit", "CAC budget, AE velocity, rep benchmark and channel scorecard"),
        ("5_90Day_Plan", "Pain Moment, plan with owner/deadline and Evidence Pack"),
        ("6_Benchmarks", "Current external sources, status and checked date"),
    ]
    for row, (tab, role) in enumerate(maps, start=11):
        kv(ws, row, tab, role, "", "NAVIGATION", "Complete tabs in numeric order", "output")
    section(ws, 18, "Submission controls")
    controls = [
        ("Outcome pricing", "NOT ALLOWED", "Attribution not yet measured for AURA"),
        ("Completion 97%", "ESTIMATE", "Replace with EVAL-PLAN-001 by 26/09/2026"),
        ("Founder-led CAC $800", "TARGET", "Replace with actual cohort CAC by 25/11/2026"),
        ("Risk Checklist", "DRAFT", "Not a security certification"),
        ("One-Pager", "LAB-READY", "External human two-minute test remains recommended"),
    ]
    for row, (field, value, note) in enumerate(controls, start=19):
        kv(ws, row, field, value, "", "EVIDENCE_STATUS", note, "output")
    ws.auto_filter.ref = "A3:E3"


def build_cost_job(wb: Workbook) -> None:
    ws = wb.create_sheet("1_Cost_Job")
    setup_sheet(ws, "1 — Cost/Job", "Cost is divided by completed jobs. Direct COGS and R&D/sales overhead remain separate.")
    job = "Một ca giám sát rủi ro cho một tuyến trong chu kỳ 15 phút được xử lý hoàn tất theo policy."
    kv(ws, 4, "S1 — Job definition", job, "completed job", "AURA-PROD-001", "Incomplete/data failure/delivery failure do not count", "output")
    section(ws, 7, "S2 — Monthly volume")
    kv(ws, 8, "Active routes", 5, "routes", "PRODUCT_SCOPE", "Base package", "input", "0")
    kv(ws, 9, "Cycles per route/day", 96, "cycles/day", "CODE", "15-minute scheduler", "input", "0")
    kv(ws, 10, "Operating days", 30, "days/month", "MODEL_ASSUMPTION", "Normalized month", "input", "0")
    kv(ws, 11, "Attempted jobs", "=B8*B9*B10", "jobs/month", "DERIVED", "routes × cycles × days", "formula", "#,##0")
    kv(ws, 12, "Completion rate", 0.97, "ratio", "ESTIMATE", "Replace with AURA Eval Results", "input", "0.0%")
    kv(ws, 13, "Completed jobs", "=B11*B12", "jobs/month", "DERIVED", "Cost/Job denominator", "formula", "#,##0")
    kv(ws, 14, "Incomplete jobs", "=B11-B13", "jobs/month", "DERIVED", "Used for triage sensitivity", "formula", "#,##0")
    section(ws, 16, "S3 — LLM pricing scenario: GPT-4o mini chatbot")
    kv(ws, 17, "Resident chat queries", 600, "queries/month", "ESTIMATE", "20/day × 30", "input", "#,##0")
    kv(ws, 18, "Queries requiring LLM", 0.70, "ratio", "ESTIMATE", "Replace with logs", "input", "0%")
    kv(ws, 19, "LLM calls", "=B17*B18", "calls/month", "DERIVED", "queries × LLM share", "formula", "#,##0")
    kv(ws, 20, "Cached input/call", 2000, "tokens", "ESTIMATE", "Validate cached_tokens", "input", "#,##0")
    kv(ws, 21, "Fresh input/call", 3000, "tokens", "ESTIMATE", "Telemetry and context", "input", "#,##0")
    kv(ws, 22, "Output/call", 450, "tokens", "ESTIMATE", "Response allowance", "input", "#,##0")
    kv(ws, 23, "Input price", 0.15, "USD/1M", "PRICE-001", "Commercial pricing scenario; checked 27/08/2026", "input", "$0.000")
    kv(ws, 24, "Cached input price", 0.075, "USD/1M", "PRICE-001", "Scenario only; validate actual provider and cached_tokens", "input", "$0.000")
    kv(ws, 25, "Output price", 0.60, "USD/1M", "PRICE-001", "Commercial pricing scenario; replace with pilot billing", "input", "$0.000")
    kv(ws, 26, "LLM cost/call", "=(B20*B24+B21*B23+B22*B25)/1000000", "USD/call", "DERIVED", "Token audit", "formula", "$0.000000")
    kv(ws, 27, "LLM monthly cost", "=B19*B26", "USD/month", "DERIVED", "Before retry", "formula", "$0.000000")
    kv(ws, 28, "LLM monthly without cache", "=B19*((B20+B21)*B23+B22*B25)/1000000", "USD/month", "DERIVED", "No-cache sensitivity", "formula", "$0.000000")
    kv(ws, 29, "Cache saving", "=(B28-B27)/B28", "ratio", "DERIVED", "Expected 14.7%", "formula", "0.0%")
    section(ws, 31, "S4 — Speech")
    kv(ws, 32, "STT/TTS", 0, "USD/month", "PRODUCT_SCOPE", "Text-only web/Telegram MVP", "input", "$0.00")
    section(ws, 34, "S5 — Infrastructure")
    kv(ws, 35, "Open-Meteo Commercial", 29, "USD/month", "VERIFY_AT_CHECKOUT", "Free API is not used commercially", "input", "$0.00")
    kv(ws, 36, "Render web + Postgres", 13, "USD/month", "PRICE-001", "Official July 2026 snapshot", "input", "$0.00")
    kv(ws, 37, "Pilot self-host Mosquitto", 3, "USD/month", "ESTIMATE", "No enterprise HA/SLA", "input", "$0.00")
    kv(ws, 38, "Logging/backups reserve", 5, "USD/month", "ESTIMATE", "Replace with bill", "input", "$0.00")
    kv(ws, 39, "Vector DB", 0, "USD/month", "PRODUCT_SCOPE", "Not used", "input", "$0.00")
    kv(ws, 40, "Telegram API", 0, "USD/month", "PRODUCT_SCOPE", "No SMS/voice", "input", "$0.00")
    kv(ws, 41, "LLM alert generation", 0, "USD/month", "CODE_SCOPE", "Deterministic base path", "input", "$0.00")
    section(ws, 43, "S6 — Retry")
    kv(ws, 44, "LLM retry rate", 0.08, "ratio", "ESTIMATE", "Replace with telemetry", "input", "0%")
    kv(ws, 45, "Retry cost", "=B27*B44", "USD/month", "DERIVED", "LLM retry only", "formula", "$0.000000")
    section(ws, 47, "S7 — HITL Variant A")
    kv(ws, 48, "LLM QA sample", 0.10, "ratio", "ESTIMATE", "Vendor labor", "input", "0%")
    kv(ws, 49, "LLM QA minutes", 2, "minutes/case", "ESTIMATE", "Pilot assumption", "input", "0")
    kv(ws, 50, "Internal loaded rate", 9, "USD/hour", "ESTIMATE", "Replace with actual", "input", "$0.00")
    kv(ws, 51, "Internal LLM QA", "=B19*B48*(B49/60)*B50", "USD/month", "DERIVED", "Vendor COGS", "formula", "$0.000000")
    kv(ws, 52, "Incomplete triage sample", 0.10, "ratio", "ESTIMATE", "Variant A review sample", "input", "0%")
    kv(ws, 53, "Triage minutes", 2, "minutes/case", "ESTIMATE", "Pilot assumption", "input", "0")
    kv(ws, 54, "Incomplete triage", "=B14*B52*(B53/60)*B50", "USD/month", "DERIVED", "Vendor COGS", "formula", "$0.000000")
    kv(ws, 55, "Direct support", 2, "hours/month", "ESTIMATE", "Controlled pilot", "input", "0.0")
    kv(ws, 56, "Direct support cost", "=B55*B50", "USD/month", "DERIVED", "Vendor COGS", "formula", "$0.000000")
    kv(ws, 57, "BQL Directive approval", 0, "USD/month", "VARIANT_A", "Customer bears approval labor", "input", "$0.00")
    section(ws, 59, "S8 — Overhead")
    kv(ws, 60, "R&D + sales overhead pool", 250, "USD/month", "ESTIMATE", "Shown separately from Direct GM", "input", "$0.00")
    section(ws, 62, "Outputs")
    kv(ws, 63, "Direct monthly COGS", "=SUM(B27,B32,B35:B41,B45,B51,B54,B56,B57)", "USD/month", "DERIVED", "Expected $93.954632", "output", "$0.000000")
    kv(ws, 64, "Direct Cost/Job", "=B63/B13", "USD/completed job", "DERIVED", "Expected $0.00672642", "output", "$0.000000")
    kv(ws, 65, "Full-loaded monthly cost", "=B63+B60", "USD/month", "DERIVED", "One-customer allocation", "output", "$0.000000")
    kv(ws, 66, "Full-loaded Cost/Job", "=B65/B13", "USD/completed job", "DERIVED", "Not used as Direct GM", "output", "$0.000000")
    ws.conditional_formatting.add("B12", CellIsRule(operator="lessThan", formula=["0.8634135"], fill=PatternFill("solid", fgColor=RED)))


def build_pricing(wb: Workbook) -> None:
    ws = wb.create_sheet("2_Pricing")
    setup_sheet(ws, "2 — Pricing", "Controlled-pilot price; all commercial claims remain gated by measured AURA completion and buyer willingness-to-pay.")
    kv(ws, 4, "Direct monthly COGS", "='1_Cost_Job'!B63", "USD/site/month", "DERIVED", "Trace to Cost/Job", "formula", "$0.000000")
    kv(ws, 5, "Direct Cost/Job", "='1_Cost_Job'!B64", "USD/completed job", "DERIVED", "Trace to Cost/Job", "formula", "$0.000000")
    kv(ws, 6, "Completed jobs", "='1_Cost_Job'!B13", "jobs/month", "DERIVED", "97% estimate denominator", "formula", "#,##0")
    kv(ws, 7, "3× floor/job", "=3*B5", "USD/job", "DERIVED", "Direct floor", "formula", "$0.000000")
    kv(ws, 8, "3× floor/site/month", "=3*B4", "USD/month", "DERIVED", "Expected $281.863896", "formula", "$0.00")
    kv(ws, 9, "Proposed pilot price", 350, "USD/site/month", "DECISION", "One site, up to five routes", "input", "$0.00")
    kv(ws, 10, "Extra active route", 50, "USD/route/month", "WTP_HYPOTHESIS", "Route 6+", "input", "$0.00")
    kv(ws, 11, "Equivalent price/job", "=B9/B6", "USD/completed job", "DERIVED", "Analytical only", "formula", "$0.000000")
    kv(ws, 12, "Direct Gross Margin", "=(B9-B4)/B9", "ratio", "DERIVED", "Target ≥60%", "output", "0.0%")
    kv(ws, 13, "Target Gross Margin", 0.60, "ratio", "POLICY", "Lab threshold", "input", "0%")
    kv(ws, 14, "Price ≥3× Direct COGS", '=IF(B9>=B8,"PASS","FAIL")', "", "CONTROL", "Must PASS", "output")
    kv(ws, 15, "GM ≥ target", '=IF(B12>=B13,"PASS","FAIL")', "", "CONTROL", "Must PASS", "output")
    section(ws, 16, "Breakeven completion")
    kv(ws, 17, "Always-on direct cost C0", "=B4-'1_Cost_Job'!B14*B18", "USD/month", "DERIVED", "Direct cost excluding incomplete triage", "formula", "$0.000000")
    kv(ws, 18, "Effective triage/incomplete", "='1_Cost_Job'!B52*('1_Cost_Job'!B53/60)*'1_Cost_Job'!B50", "USD/incomplete", "DERIVED", "10% sample × 2 min × $9", "formula", "$0.000000")
    kv(ws, 19, "Attempted jobs", "='1_Cost_Job'!B11", "jobs/month", "DERIVED", "Sensitivity input", "formula", "#,##0")
    kv(ws, 20, "Breakeven completion", "=1-((B9*(1-B13)-B17)/(B19*B18))", "ratio", "DERIVED", "Expected 86.3414%", "output", "0.0%")
    kv(ws, 21, "Current completion", "='1_Cost_Job'!B12", "ratio", "ESTIMATE", "Replace with Eval Results", "formula", "0.0%")
    kv(ws, 22, "Buffer vs breakeven", "=B21-B20", "percentage points", "DERIVED", "Unverified until Eval", "formula", "0.0%")
    section(ws, 24, "Sensitivity at proposed price")
    headers = ["Completion", "Completed jobs", "Incomplete jobs", "Direct COGS", "Cost/Job", "GM", "Result"]
    for col, value in enumerate(headers, 1):
        ws.cell(25, col, value)
    write_header(ws, 25, headers)
    for row, rate in enumerate([0.50, 0.60, 0.70, 0.80, 0.90, 0.97], start=26):
        ws.cell(row, 1, rate)
        ws.cell(row, 2, f"=$B$19*A{row}")
        ws.cell(row, 3, f"=$B$19-B{row}")
        ws.cell(row, 4, f"=$B$17+C{row}*$B$18")
        ws.cell(row, 5, f"=D{row}/B{row}")
        ws.cell(row, 6, f"=($B$9-D{row})/$B$9")
        ws.cell(row, 7, f'=IF(F{row}>=$B$13,"PASS","FAIL")')
        for col in range(1, 8):
            cell = ws.cell(row, col)
            cell.font = Font(name="Arial", size=8.5, color=TEXT)
            cell.border = BORDER
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.fill = PatternFill("solid", fgColor=YELLOW if col == 1 else GREY)
        ws.cell(row, 1).number_format = "0%"
        ws.cell(row, 4).number_format = "$0.00"
        ws.cell(row, 5).number_format = "$0.00000"
        ws.cell(row, 6).number_format = "0.0%"
    section(ws, 34, "Price anchors — discovery estimates")
    kv(ws, 35, "Monitoring hours/day", 2, "hours/day", "DISCOVERY_ESTIMATE", "Validate with BQL", "input", "0.0")
    kv(ws, 36, "Loaded labor rate", "='1_Cost_Job'!B50", "USD/hour", "ESTIMATE", "Same labor assumption", "formula", "$0.00")
    kv(ws, 37, "Monitoring labor/month", "=B35*30*B36", "USD/month", "DERIVED", "Expected $540", "formula", "$0.00")
    kv(ws, 38, "Monitoring anchor 50%", "=B37*0.5", "USD/month", "DERIVED", "Lower bound", "formula", "$0.00")
    kv(ws, 39, "Monitoring anchor 70%", "=B37*0.7", "USD/month", "DERIVED", "Upper bound", "formula", "$0.00")
    kv(ws, 40, "Fully-loaded operator", 700, "USD/month", "DISCOVERY_ESTIMATE", "Validate with BQL", "input", "$0.00")
    kv(ws, 41, "Operator anchor 50%", "=B40*0.5", "USD/month", "DERIVED", "Lower bound", "formula", "$0.00")
    kv(ws, 42, "Operator anchor 70%", "=B40*0.7", "USD/month", "DERIVED", "Upper bound", "formula", "$0.00")
    kv(ws, 43, "Selected price", "=B9", "USD/month", "DECISION", "Bottom of overlap $350–$378", "output", "$0.00")
    section(ws, 45, "Stress cases")
    stress_headers = ["Scenario", "Direct COGS", "Price", "GM", "3× floor", "Result"]
    write_header(ws, 46, stress_headers)
    scenarios = [
        ("Base", "=B4", "=B9"),
        ("Weather Professional $99", "=B4-'1_Cost_Job'!B35+99", "=B9"),
        ("Managed MQTT $248.20", "=B4-'1_Cost_Job'!B37+248.2", "=B9"),
        ("Weather + managed MQTT", "=B4-'1_Cost_Job'!B35+99-'1_Cost_Job'!B37+248.2", "=B9"),
        ("All incomplete manually handled", "=B17+'1_Cost_Job'!B14*(2/60)*'1_Cost_Job'!B50", "=B9"),
        ("Half realizable ARPU", "=B4", "=B9/2"),
    ]
    for row, (name, cogs, price) in enumerate(scenarios, start=47):
        ws.cell(row, 1, name)
        ws.cell(row, 2, cogs)
        ws.cell(row, 3, price)
        ws.cell(row, 4, f"=(C{row}-B{row})/C{row}")
        ws.cell(row, 5, f"=3*B{row}")
        ws.cell(row, 6, f'=IF(AND(D{row}>=$B$13,C{row}>=E{row}),"PASS","FAIL")')
        for col in range(1, 7):
            ws.cell(row, col).border = BORDER
            ws.cell(row, col).font = Font(name="Arial", size=8.5, color=TEXT)
            ws.cell(row, col).alignment = Alignment(wrap_text=True, vertical="top")
        for col in [2, 3, 5]:
            ws.cell(row, col).number_format = "$0.00"
        ws.cell(row, 4).number_format = "0.0%"
    for col, width in {6: 16, 7: 14}.items():
        ws.column_dimensions[get_column_letter(col)].width = width


def build_value_metric(wb: Workbook) -> None:
    ws = wb.create_sheet("3_Value_Metric")
    setup_sheet(ws, "3 — Value Metric", "Scores describe AURA today, not the roadmap. Outcome pricing remains blocked without measured Attribution.")
    section(ws, 4, "Attribution — 1 low, 5 high")
    attr = [
        ("Job is defined and countable", 4, "Defined; no production dashboard"),
        ("Input → decision → alert trace", 3, "Audit design; pilot trace pending"),
        ("Business outcome caused by AURA", 1, "No causal evidence"),
        ("Independent real-event Eval", 1, "Planned, not measured"),
        ("Billing dispute can be reproduced", 3, "Technical trace exists; commercial policy pending"),
    ]
    for row, (label, score, note) in enumerate(attr, start=5):
        kv(ws, row, label, score, "score/5", "ASSESSMENT", note, "input", "0")
    kv(ws, 10, "Attribution total", "=SUM(B5:B9)", "score/25", "DERIVED", "Expected 12/25 = 2.4/5", "formula", "0")
    section(ws, 11, "Autonomy — 1 low, 5 high")
    autonomy = [
        ("Automatic data collection and trigger", 4, "Scheduled workflow"),
        ("Automatic risk classification", 4, "Model/rule with safe fallback"),
        ("Automatic output delivery", 3, "Advisory automatic; Directive HITL"),
        ("Automatic error/edge handling", 4, "Retry, suppression, insufficient data"),
        ("End-to-end without human", 2, "Directive requires BQL"),
    ]
    for row, (label, score, note) in enumerate(autonomy, start=12):
        kv(ws, row, label, score, "score/5", "ASSESSMENT", note, "input", "0")
    kv(ws, 17, "Autonomy total", "=SUM(B12:B16)", "score/25", "DERIVED", "Expected 17/25 = 3.4/5", "formula", "0")
    kv(ws, 18, "Matrix suggestion", "Usage", "", "DERIVED", "Low-medium Attribution × medium Autonomy", "output")
    kv(ws, 19, "Market override", "Hybrid", "", "DECISION", "Always-on site cost + route-month expansion", "input")
    kv(ws, 20, "Selected Value Metric", "Hybrid: site-month + active route-month above five included routes", "", "DECISION", "Customer buys coverage, not API calls or alert count", "output")
    kv(ws, 21, "Base package", "$350/site/month; up to 5 active routes", "", "DECISION", "Dashboard, audit, Telegram/webhook, basic support", "output")
    kv(ws, 22, "Expansion", "$50/active route/month from route 6", "", "WTP_HYPOTHESIS", "Validate in paid pilot", "input")
    kv(ws, 23, "Outcome pricing", "NOT ALLOWED", "", "EVIDENCE_GATE", "AURA Attribution not measured", "output")
    section(ws, 25, "Benchmarks")
    write_header(ws, 26, ["Product", "Metric/packaging", "Published price", "Checked", "Source"])
    benchmarks = [
        ("Tomorrow.io Weather API", "Monitored location / alert / API coverage", "Free 1 location + 1 alert; Enterprise custom", "27/08/2026", "https://www.tomorrow.io/weather-api/"),
        ("Everbridge 360", "People, locations, geographic areas and complexity", "Custom pricing", "27/08/2026", "https://www.everbridge.com/platform/critical-event-management/"),
    ]
    for row, values in enumerate(benchmarks, start=27):
        for col, value in enumerate(values, start=1):
            ws.cell(row, col, value)
            ws.cell(row, col).border = BORDER
            ws.cell(row, col).font = Font(name="Arial", size=8.5, color=TEXT)
            ws.cell(row, col).alignment = Alignment(wrap_text=True, vertical="top")
        hyperlink(ws.cell(row, 5), values[4], "Official source")
    section(ws, 30, "Decision Note")
    note = (
        "Chọn Hybrid. Attribution 2.4/5 vì job/audit đã định nghĩa nhưng chưa có real-event Eval/Pilot; "
        "Autonomy 3.4/5 vì Advisory tự động còn Directive cần BQL. Matrix nghiêng Usage, nhưng site-month "
        "+ route-month phù hợp chi phí luôn bật, hóa đơn dự đoán được và benchmark coverage packaging."
    )
    kv(ws, 31, "Three-sentence note", note, "", "DECISION", "Market Override documented", "output")


def build_channel(wb: Workbook) -> None:
    ws = wb.create_sheet("4_Channel_Fit")
    setup_sheet(ws, "4 — Channel Fit", "One channel for 90 days: Sales-Led as a capped founder-led paid-pilot motion, not a hired AE team.")
    section(ws, 4, "Channel Affordability")
    kv(ws, 5, "Monthly ARPU", "='2_Pricing'!B9", "USD/customer/month", "DECISION", "Controlled-pilot package", "formula", "$0.00")
    kv(ws, 6, "Direct Gross Margin", "='2_Pricing'!B12", "ratio", "DERIVED", "Pricing output", "formula", "0.0%")
    kv(ws, 7, "Monthly gross profit", "=B5*B6", "USD/customer/month", "DERIVED", "ARPU × GM", "formula", "$0.000000")
    kv(ws, 8, "Segment/payback", 18, "months", "MID_MARKET_DECISION", "Multi-stakeholder buying motion", "input", "0")
    kv(ws, 9, "CAC budget", "=B7*B8", "USD/customer", "DERIVED", "Expected $4,608.82", "output", "$0.00")
    kv(ws, 10, "SMB stress payback", 12, "months", "BENCHMARK", "Conservative classification", "input", "0")
    kv(ws, 11, "SMB CAC budget", "=B7*B10", "USD/customer", "DERIVED", "Expected $3,072.54", "formula", "$0.00")
    section(ws, 13, "AE velocity")
    kv(ws, 14, "Annualized ACV", "=B5*12", "USD/customer/year", "DERIVED", "Expected $4,200", "formula", "$0.00")
    kv(ws, 15, "Reference AE quota", 500000, "USD/year", "HISTORICAL_HEURISTIC", "Tunguz 2016; not hiring plan", "input", "$#,##0")
    kv(ws, 16, "Working days", 240, "days/year", "MODEL_ASSUMPTION", "20 × 12", "input", "0")
    kv(ws, 17, "Deals/AE/year", "=B15/B14", "deals/year", "DERIVED", "Expected 119.05", "formula", "0.00")
    kv(ws, 18, "Deals/AE/day", "=B17/B16", "deals/day", "DERIVED", "Expected 0.496; velocity passes", "output", "0.000")
    section(ws, 20, "Rep-driven benchmark")
    kv(ws, 21, "Cost/opportunity", 8000, "USD/opportunity", "GTM-001", "Mid-market benchmark", "input", "$#,##0")
    kv(ws, 22, "Win rate", 0.25, "ratio", "LAB_ASSUMPTION", "Not AURA actual", "input", "0%")
    kv(ws, 23, "Rep-driven CAC", "=B21/B22", "USD/customer", "DERIVED", "Expected $32,000", "output", "$#,##0")
    kv(ws, 24, "Gap vs CAC budget", "=B23/B9", "multiple", "DERIVED", "Expected 6.94×", "output", '0.00"×"')
    kv(ws, 25, "POC conversion sensitivity", 0.50, "ratio", "GTM-001", "Not AURA actual", "input", "0%")
    section(ws, 27, "Founder-led paid-pilot motion")
    kv(ws, 28, "Qualified opportunities", 8, "opportunities/90d", "TARGET", "Named accounts only", "input", "0")
    kv(ws, 29, "Paid pilot wins", 2, "customers/90d", "TARGET", "Actual wins required", "input", "0")
    kv(ws, 30, "Founder hours/opportunity", 10, "hours", "PLAN_ESTIMATE", "Track actual", "input", "0")
    kv(ws, 31, "Founder labor rate", 9, "USD/hour", "ESTIMATE", "Same internal rate", "input", "$0.00")
    kv(ws, 32, "Founder labor total", "=B28*B30*B31", "USD/90d", "DERIVED", "Expected $720", "formula", "$0.00")
    kv(ws, 33, "Cash spend cap", 880, "USD/90d", "TARGET_CAP", "Visits + tools + collateral", "input", "$0.00")
    kv(ws, 34, "Total acquisition cost", "=B32+B33", "USD/90d", "DERIVED", "Expected $1,600", "formula", "$0.00")
    kv(ws, 35, "Target founder-led CAC", "=B34/B29", "USD/customer", "TARGET", "Expected $800; not actual", "output", "$0.00")
    kv(ws, 36, "Target payback", "=B35/B7", "months", "DERIVED", "Expected 3.12", "output", "0.00")
    section(ws, 38, "Scorecard — 1 low, 5 high")
    score_headers = ["Criterion", "PLG", "Sales-Led", "Partner-Led", "Evidence note"]
    write_header(ws, 39, score_headers)
    scores = [
        ("Buyer access today", 1, 3, 1, "No partner relationship; founder can build direct list"),
        ("Fit multi-stakeholder/safety", 1, 5, 4, "Discovery and procurement required"),
        ("90-day affordability", 5, 4, 4, "Founder-led capped; partner economics unverified"),
        ("Speed to evidence", 2, 5, 2, "Direct pilot creates decision-quality evidence"),
        ("Product readiness", 1, 4, 2, "No self-serve or partner package"),
        ("Control customer/evidence", 2, 5, 2, "Direct access to objections and logs"),
    ]
    for row, values in enumerate(scores, start=40):
        for col, value in enumerate(values, start=1):
            ws.cell(row, col, value)
            ws.cell(row, col).border = BORDER
            ws.cell(row, col).font = Font(name="Arial", size=8.5, color=TEXT)
            ws.cell(row, col).alignment = Alignment(wrap_text=True, vertical="top")
    for col in range(1, 6):
        ws.cell(46, col).border = BORDER
        ws.cell(46, col).font = Font(name="Arial", size=9, bold=True, color=TEXT)
        ws.cell(46, col).fill = PatternFill("solid", fgColor=GREEN)
    ws.cell(46, 1, "TOTAL")
    ws.cell(46, 2, "=SUM(B40:B45)")
    ws.cell(46, 3, "=SUM(C40:C45)")
    ws.cell(46, 4, "=SUM(D40:D45)")
    ws.cell(46, 5, "Sales-Led wins only as founder-led paid pilot")
    kv(ws, 48, "Selected channel", "Sales-Led — founder-led paid pilot", "", "DECISION", "One channel; no AE hire; no PLG/partner parallel motion", "output")


def build_plan(wb: Workbook) -> None:
    ws = wb.create_sheet("5_90Day_Plan")
    setup_sheet(ws, "5 — Pain Moment, 90-Day Plan & Evidence", "Targets are not actual results. Missing evidence always has an owner, deadline and minimum content.")
    kv(ws, 4, "Pain Moment", "06:00 trước cao điểm sáng; BQL đối chiếu rủi ro tuyến để quyết định cảnh báo; đang ở Telegram vận hành và approval queue.", "", "PAIN_HYPOTHESIS", "Validate in ≥4/5 BQL interviews", "input")
    kv(ws, 5, "Integration surface", "Telegram action card → deep link đúng Directive approval item", "", "DECISION", "No generic homepage/new app", "output")
    kv(ws, 6, "Owner", "Dương Tiến Dũng", "", "ACCOUNTABLE", "Sole evidenced owner", "output")
    section(ws, 7, "90-Day Plan — start 27/08/2026")
    headers = ["Phase", "Objective", "Action", "Metric", "Target", "Owner", "Deadline", "Status", "Evidence ID"]
    for col, header in enumerate(headers, start=1):
        ws.cell(8, col, header)
    write_header(ws, 8, headers)
    for index, item in enumerate(PLAN_ROWS, start=9):
        values = [
            item["phase"], item["objective"], item["action"], item["metric"],
            item["target"], item["owner"], item["deadline"], item["status"], item["evidence_id"],
        ]
        for col, value in enumerate(values, start=1):
            cell = ws.cell(index, col, value)
            cell.border = BORDER
            cell.font = Font(name="Arial", size=7.5, color=TEXT)
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            if col in (5, 7, 8):
                cell.fill = PatternFill("solid", fgColor=YELLOW)
        ws.row_dimensions[index].height = 40
    section(ws, 26, "Evidence Pack")
    ev_headers = ["Asset", "Evidence ID", "Current state", "Minimum content", "Owner", "Deadline", "Status", "Submission rule"]
    write_header(ws, 27, ev_headers)
    for index, item in enumerate(EVIDENCE_ROWS, start=28):
        values = [item[key] for key in ["asset", "evidence_id", "current_state", "minimum_content", "owner", "deadline", "status", "submission_rule"]]
        for col, value in enumerate(values, start=1):
            cell = ws.cell(index, col, value)
            cell.border = BORDER
            cell.font = Font(name="Arial", size=8, color=TEXT)
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            cell.fill = PatternFill("solid", fgColor=YELLOW if col in (6, 7) else "F8FAFC")
        ws.row_dimensions[index].height = 58
    widths = [24, 23, 40, 58, 23, 16, 22, 45, 18]
    for col, width in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(col)].width = width
    ws.freeze_panes = "A9"
    ws.auto_filter.ref = f"A8:I{8 + len(PLAN_ROWS)}"


def build_benchmarks(wb: Workbook) -> None:
    ws = wb.create_sheet("6_Benchmarks")
    ws.sheet_view.showGridLines = False
    ws.freeze_panes = "A4"
    ws.merge_cells("A1:G1")
    ws["A1"] = "6 — Benchmarks and source lock"
    ws["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws["A1"].font = Font(name="Arial", size=16, bold=True, color=WHITE)
    ws.merge_cells("A2:G2")
    ws["A2"] = "All external numbers need an official URL, checked date and status. VERIFY_AT_CHECKOUT is not a confirmed current price."
    ws["A2"].font = Font(name="Arial", size=9, italic=True, color="4B5563")
    headers = ["Evidence ID", "Item", "Value", "Unit", "Checked", "Status", "Official source"]
    write_header(ws, 3, headers)
    rows = [
        ("PRICE-001", "GPT-4o mini pricing scenario — input", 0.15, "USD/1M tokens", "27/08/2026", "PUBLISHED", "https://developers.openai.com/api/docs/models/gpt-4o-mini"),
        ("PRICE-001", "GPT-4o mini pricing scenario — cached input", 0.075, "USD/1M tokens", "27/08/2026", "PUBLISHED", "https://developers.openai.com/api/docs/models/gpt-4o-mini"),
        ("PRICE-001", "GPT-4o mini pricing scenario — output", 0.60, "USD/1M tokens", "27/08/2026", "PUBLISHED", "https://developers.openai.com/api/docs/models/gpt-4o-mini"),
        ("PRICE-001", "Open-Meteo Commercial Standard", 29, "USD/month", "27/08/2026", "VERIFY_AT_CHECKOUT", "https://open-meteo.com/en/pricing"),
        ("PRICE-001", "Render web + basic Postgres", 13, "USD/month", "27/08/2026", "PUBLISHED_SNAPSHOT", "https://render.com/articles/how-much-does-cloud-application-hosting-cost-for-small-businesses"),
        ("PRICE-001", "HiveMQ Starter compute", 248.20, "USD/month at 730h", "27/08/2026", "STRESS_CASE", "https://www.hivemq.com/products/mqtt-cloud-broker/"),
        ("VALUE-001", "Tomorrow.io Weather API", "Free 1 location + 1 alert; enterprise custom", "coverage pricing", "27/08/2026", "PUBLISHED", "https://www.tomorrow.io/weather-api/"),
        ("VALUE-001", "Everbridge 360", "Custom", "people/locations/areas", "27/08/2026", "PUBLISHED", "https://www.everbridge.com/platform/critical-event-management/"),
        ("GTM-001", "Bessemer mid-market CAC payback", 18, "months", "27/08/2026", "BENCHMARK", "https://www.bvp.com/atlas/scaling-to-100-million"),
        ("GTM-001", "Tunguz reference AE quota", 500000, "USD/year", "27/08/2026", "HISTORICAL_HEURISTIC", "https://tomtunguz.com/smallest-acv-to-justify-inside-sales-team/"),
        ("GTM-001", "ICONIQ mid-market cost/opportunity", 8000, "USD/opportunity", "27/08/2026", "LAB_TRANSCRIPTION", "https://www.iconiq.com/growth/reports/state-of-go-to-market-2026"),
        ("RISK-001", "OpenAI API data controls", "No training unless opt in; default abuse monitoring up to 30 days", "policy", "27/08/2026", "PUBLISHED", "https://developers.openai.com/api/docs/guides/your-data"),
    ]
    for row_idx, values in enumerate(rows, start=4):
        for col, value in enumerate(values, start=1):
            cell = ws.cell(row_idx, col, value)
            cell.border = BORDER
            cell.font = Font(name="Arial", size=8.5, color=TEXT)
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            if col == 6 and "VERIFY" in str(value):
                cell.fill = PatternFill("solid", fgColor=RED)
        hyperlink(ws.cell(row_idx, 7), values[6], "Official source")
        ws.row_dimensions[row_idx].height = 35
    widths = [16, 34, 34, 24, 15, 24, 24]
    for col, width in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(col)].width = width
    ws.auto_filter.ref = f"A3:G{3 + len(rows)}"


def style_workbook(wb: Workbook) -> None:
    for ws in wb.worksheets:
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.page_margins.left = 0.25
        ws.page_margins.right = 0.25
        ws.page_margins.top = 0.5
        ws.page_margins.bottom = 0.5
        ws.oddFooter.center.text = "AURA Day 25 | Dương Tiến Dũng | 27/08/2026"
        ws.oddFooter.center.size = 8


def build_workbook() -> None:
    wb = Workbook()
    wb.properties.creator = "Dương Tiến Dũng"
    wb.properties.title = "AURA Day 25 Monetization Model"
    wb.properties.subject = "AI Pricing, GTM and Evidence"
    wb.properties.description = "Traceable Cost/Job, Pricing, Value Metric, Channel Fit, 90-Day Plan and Evidence Pack."
    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    wb.calculation.calcMode = "auto"
    build_readme(wb)
    build_cost_job(wb)
    build_pricing(wb)
    build_value_metric(wb)
    build_channel(wb)
    build_plan(wb)
    build_benchmarks(wb)
    style_workbook(wb)
    wb.save(OUTPUT_XLSX)


def pdf_paragraph(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(text, style)


def resolve_pdf_fonts() -> tuple[Path, Path]:
    candidates = [
        (Path("C:/Windows/Fonts/arial.ttf"), Path("C:/Windows/Fonts/arialbd.ttf")),
        (Path("/usr/share/fonts/truetype/croscore/Arimo-Regular.ttf"), Path("/usr/share/fonts/truetype/croscore/Arimo-Bold.ttf")),
    ]
    for regular, bold in candidates:
        if regular.exists() and bold.exists():
            return regular, bold
    raise FileNotFoundError("Arial/Arimo compatible fonts were not found on this machine")


def build_pdf() -> None:
    font_regular, font_bold = resolve_pdf_fonts()
    pdfmetrics.registerFont(TTFont("Arial", str(font_regular)))
    pdfmetrics.registerFont(TTFont("Arial-Bold", str(font_bold)))

    doc = SimpleDocTemplate(
        str(OUTPUT_PDF),
        pagesize=A4,
        leftMargin=12 * mm,
        rightMargin=12 * mm,
        topMargin=10 * mm,
        bottomMargin=9 * mm,
        title="AURA Monetization One-Pager",
        author="Dương Tiến Dũng",
        subject="AI Pricing, GTM and Evidence",
    )
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("TitleVN", parent=styles["Title"], fontName="Arial-Bold", fontSize=15, leading=17, textColor=colors.white, alignment=TA_LEFT)
    subtitle_style = ParagraphStyle("SubtitleVN", parent=styles["Normal"], fontName="Arial", fontSize=7.6, leading=9.4, textColor=colors.HexColor("#EAF3F8"))
    block_title = ParagraphStyle("BlockTitle", parent=styles["Heading2"], fontName="Arial-Bold", fontSize=9, leading=10.5, textColor=colors.white, spaceAfter=0)
    body = ParagraphStyle("BodyVN", parent=styles["BodyText"], fontName="Arial", fontSize=7.1, leading=8.7, textColor=colors.HexColor("#1F2937"), spaceAfter=0)
    body_bold = ParagraphStyle("BodyBold", parent=body, fontName="Arial-Bold")
    small = ParagraphStyle("SmallVN", parent=body, fontSize=6.4, leading=7.7, textColor=colors.HexColor("#4B5563"))
    center = ParagraphStyle("CenterVN", parent=body_bold, alignment=TA_CENTER, fontSize=8, leading=9.5)

    story = []
    header = Table(
        [[pdf_paragraph("AURA | MONETIZATION ONE-PAGER", title_style), pdf_paragraph("Dương Tiến Dũng · 2A202602020<br/>Source lock: 27/08/2026", subtitle_style)]],
        colWidths=[126 * mm, 45 * mm],
    )
    header.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#17365D")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (1, 0), (1, 0), "RIGHT"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(header)
    story.append(Spacer(1, 3 * mm))

    position = Table([[pdf_paragraph("<b>Buyer:</b> Giám đốc vận hành/Giám đốc BQL · <b>Budget:</b> Vận hành & an toàn cư dân", body_bold)], [pdf_paragraph("AURA chuyển dữ liệu thời tiết thành cảnh báo và kế hoạch ứng phó theo tuyến trước giờ cư dân di chuyển. Lead time 30–60 phút là <b>PRODUCT_TARGET</b>, chưa phải kết quả pilot.", body)]], colWidths=[171 * mm])
    position.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EAF3F8")),
        ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#9FBAD0")),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(position)
    story.append(Spacer(1, 2.5 * mm))

    cards = [
        ("PRICE", "$350/site/month", "Hybrid · ≤5 routes"),
        ("DIRECT GM", "73,2%", "97% completion ESTIMATE"),
        ("BREAKEVEN", "86,3%", "completion for 60% GM"),
        ("CHANNEL", "Founder-led", "paid pilot · 90 days"),
    ]
    card_cells = []
    for label, value, note in cards:
        card_cells.append(pdf_paragraph(f"<font color='#52718A'>{label}</font><br/><font size='11'><b>{value}</b></font><br/><font size='6'>{note}</font>", center))
    card_table = Table([card_cells], colWidths=[42.75 * mm] * 4)
    card_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#B7C9D6")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(card_table)
    story.append(Spacer(1, 2.5 * mm))

    def block(title: str, rows: list[tuple[str, str, str]]) -> KeepTogether:
        title_table = Table([[pdf_paragraph(title, block_title)]], colWidths=[171 * mm])
        title_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#17365D")),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]))
        data = []
        for label, value, trace in rows:
            data.append([pdf_paragraph(f"<b>{label}</b>", body), pdf_paragraph(value, body), pdf_paragraph(trace, small)])
        table = Table(data, colWidths=[34 * mm, 107 * mm, 30 * mm])
        table.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#C9D5DF")),
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EAF3F8")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 2.5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ]))
        return KeepTogether([title_table, table])

    pricing_rows = [
        ("Value Metric", "Hybrid: site-month + $50/active route-month từ tuyến 6; không tính theo alert/outcome.", "3_Value_Metric!B20"),
        ("Job & Cost", "Một tuyến/chu kỳ 15 phút hoàn tất. Direct Cost/Job <b>$0,00673</b>; Direct COGS <b>$93,95/tháng</b>.", "1_Cost_Job!B4,B63:B64"),
        ("Floor & Price", "3× floor <b>$281,86</b>; controlled-pilot price <b>$350/site/tháng</b>, ≤5 tuyến.", "2_Pricing!B8:B10"),
        ("GM & Breakeven", "Direct GM <b>73,2%</b>; cần completion <b>≥86,3%</b> để giữ GM ≥60%.", "2_Pricing!B12,B20"),
        ("Benchmarks", "Tomorrow.io: coverage theo monitored location/weather alert; Free 1 location + 1 alert, Enterprise custom. Everbridge 360: people/locations/geographic areas; custom pricing.", "3_Value_Metric!A27:E28"),
        ("Gate", "97% completion là <b>ESTIMATE</b>. GPT-4o mini là pricing scenario, không phải measured runtime billing. Managed MQTT hoặc ARPU $175 làm mô hình gãy → reprice/repackage.", "2_Pricing!A24:G31"),
    ]
    story.append(block("1 | PRICING — Budget: Operations & Resident Safety", pricing_rows))
    story.append(Spacer(1, 2.3 * mm))

    gtm_rows = [
        ("One channel", "<b>Sales-Led — founder-led paid pilot</b>; không tuyển AE, không chạy PLG/Partner song song.", "4_Channel_Fit!B48"),
        ("Affordability", "CAC budget <b>$4.608,82</b>. Rep CAC <b>$32.000</b> = <b>6,94×</b> budget; target founder CAC ≤<b>$800</b>.", "4_Channel_Fit!B9,B23:B24,B35"),
        ("Pain Moment", "<b>06:00</b>; BQL đối chiếu rủi ro tuyến; đang ở <b>Telegram + approval queue</b>.", "5_90Day_Plan!B4"),
        ("Embed", "Telegram action card → deep link đúng Directive approval item; không mở homepage chung.", "5_90Day_Plan!B5"),
        ("90-day gates", "30 accounts → 15 contacts → 8 opportunities → 4 proposals → 2 paid pilots; CAC ≤$800, completion ≥90%, GM ≥60%.", "5_90Day_Plan!A9:H24"),
    ]
    story.append(block("2 | GTM — Founder-led paid pilot for one narrow ICP", gtm_rows))
    story.append(Spacer(1, 2.3 * mm))

    evidence_rows = [
        ("Eval Results", "<b>PLANNED · 26/09</b> — ≥300 cases; completion/delivery/approval bypass/lead time/limitations.", "5_90Day_Plan!A28:H28"),
        ("Risk Checklist", "<b>DRAFT · 11/10</b> — data flow, API config, access, incident, export/delete. Không phải certification.", "5_90Day_Plan!A29:H29"),
        ("Pilot Report", "<b>PLANNED · 25/11</b> — 30 ngày; results, COGS/GM, incidents, limitations, customer confirmation.", "5_90Day_Plan!A30:H30"),
        ("Evidence rule", "Chỉ <b>MEASURED_AURA</b> được dùng để claim kết quả. Outcome pricing bị khóa đến khi Attribution được chứng minh.", "Evidence Register"),
    ]
    story.append(block("3 | EVIDENCE — What Procurement can verify", evidence_rows))
    story.append(Spacer(1, 2.3 * mm))

    decision = Table([[pdf_paragraph("<b>DECISION:</b> Proceed with a paid controlled pilot, not scale. Expand only after reliability, GM, CAC and risk gates pass. OpenAI API policy is not AURA control evidence; project configuration and data-flow proof remain required.", body)]], colWidths=[171 * mm])
    decision.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FFF2CC")),
        ("BOX", (0, 0), (-1, -1), 0.7, colors.HexColor("#C99A2E")),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(decision)
    story.append(Spacer(1, 2 * mm))
    story.append(pdf_paragraph("Evidence source: AURA Evidence Register · Currency model: 26.000 VND/USD · All ESTIMATE/TARGET/DRAFT labels are intentional and must remain until replaced by measured evidence.", small))
    doc.build(story)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_workbook() -> dict:
    wb = load_workbook(OUTPUT_XLSX, data_only=False)
    expected_sheets = ["0_README", "1_Cost_Job", "2_Pricing", "3_Value_Metric", "4_Channel_Fit", "5_90Day_Plan", "6_Benchmarks"]
    assert wb.sheetnames == expected_sheets, wb.sheetnames
    checks = {
        "cost_formula": wb["1_Cost_Job"]["B64"].value == "=B63/B13",
        "gm_formula": wb["2_Pricing"]["B12"].value == "=(B9-B4)/B9",
        "breakeven_formula": wb["2_Pricing"]["B20"].value == "=1-((B9*(1-B13)-B17)/(B19*B18))",
        "channel_decision": wb["4_Channel_Fit"]["B48"].value == "Sales-Led — founder-led paid pilot",
        "pain_moment": "06:00" in wb["5_90Day_Plan"]["B4"].value,
        "evidence_rows": [wb["5_90Day_Plan"].cell(row, 1).value for row in range(28, 31)] == ["Eval Results", "Risk Checklist", "Pilot Report"],
    }
    assert all(checks.values()), checks
    return {"sheets": wb.sheetnames, "formula_checks": checks}


def main() -> None:
    build_workbook()
    build_pdf()
    workbook_validation = validate_workbook()
    manifest = {
        "generated_at": "2026-08-27T00:00:00+07:00",
        "builder": "scripts/build_submission.py",
        "files": {
            OUTPUT_XLSX.name: {"sha256": sha256(OUTPUT_XLSX), "bytes": OUTPUT_XLSX.stat().st_size},
            OUTPUT_PDF.name: {"sha256": sha256(OUTPUT_PDF), "bytes": OUTPUT_PDF.stat().st_size},
        },
        "workbook_validation": workbook_validation,
        "manual_arithmetic_expectations": {
            "direct_cogs_usd": 93.954632,
            "direct_cost_per_completed_job_usd": 0.00672641981672394,
            "price_floor_usd_per_site_month": 281.863896,
            "proposed_price_usd_per_site_month": 350.0,
            "direct_gross_margin": 0.731558194285714,
            "breakeven_completion": 0.8634135,
            "cac_budget_usd": 4608.816624,
            "rep_cac_usd": 32000.0,
            "rep_cac_gap": 6.94321397674251,
            "target_founder_cac_usd": 800.0,
        },
    }
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

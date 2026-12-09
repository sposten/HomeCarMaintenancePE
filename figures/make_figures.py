#!/usr/bin/env python3
"""Generate 7 clean, print-ready SVG figures for:
The "Pro Enough" Guide to Home & Car Maintenance.

Pure Python 3 standard library. Run:
    python3 figures/make_figures.py
"""
from __future__ import annotations

import math
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent

FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
INK = "#0f172a"
SLATE = "#475569"
MUTED = "#64748b"
LIGHT_BG = "#f8fafc"
BORDER = "#cbd5e1"
BLUE = "#2563eb"
BLUE_BG = "#eff6ff"
GREEN = "#16a34a"
GREEN_BG = "#f0fdf4"
RED = "#dc2626"
RED_BG = "#fef2f2"
AMBER = "#d97706"
AMBER_BG = "#fffbeb"
ORANGE = "#ea580c"
ORANGE_BG = "#fff7ed"
PURPLE = "#7c3aed"
PURPLE_BG = "#f5f3ff"


def svg_wrap(w: int, h: int, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" fill="{INK}">\n'
        f"  <defs>\n"
        f"    <style>\n"
        f"      text {{ font-family: {FONT}; }}\n"
        f"      .mono {{ font-family: {MONO}; }}\n"
        f"      .title {{ font-size: 14.5px; font-weight: 700; fill: {INK}; }}\n"
        f"      .subtitle {{ font-size: 10.5px; fill: {SLATE}; }}\n"
        f"      .sub {{ font-size: 11.5px; font-weight: 700; fill: {SLATE}; }}\n"
        f"      .lbl {{ font-size: 11px; font-weight: 700; fill: {INK}; }}\n"
        f"      .body {{ font-size: 10px; fill: {INK}; }}\n"
        f"      .sm {{ font-size: 9.5px; fill: {SLATE}; }}\n"
        f"      .hdr {{ font-size: 10.5px; font-weight: 700; fill: #ffffff; }}\n"
        f"    </style>\n"
        f'    <marker id="arrowBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{BLUE}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowSlate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{SLATE}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowGreen" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{GREEN}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowRed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{RED}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowAmber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{AMBER}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowOrange" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{ORANGE}"/>\n'
        f"    </marker>\n"
        f"{defs}\n"
        f"  </defs>\n"
        f'  <rect width="{w}" height="{h}" fill="#ffffff" stroke="{BORDER}" stroke-width="1" rx="8"/>\n'
        f"{body}\n"
        f"</svg>\n"
    )


def add_lines(
    parts: list[str],
    x: float,
    y: float,
    lines: list[str],
    cls: str = "sm",
    line_h: float = 14.0,
    anchor: str = "start",
    fill: str | None = None,
    weight: str | None = None,
) -> None:
    for i, line in enumerate(lines):
        attrs = f'x="{x}" y="{y + i * line_h}" class="{cls}" text-anchor="{anchor}"'
        if fill:
            attrs += f' fill="{fill}"'
        if weight:
            attrs += f' font-weight="{weight}"'
        parts.append(f"  <text {attrs}>{escape(line)}</text>")


def card(
    parts: list[str],
    x: int,
    y: int,
    w: int,
    h: int,
    header: str,
    lines: list[str],
    accent: str = BLUE,
    bg: str = BLUE_BG,
    header_h: int = 24,
) -> None:
    parts.append(
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{bg}" stroke="{accent}" stroke-width="1.5"/>'
    )
    parts.append(
        f'  <rect x="{x}" y="{y}" width="{w}" height="{header_h}" rx="6" fill="{accent}"/>'
    )
    parts.append(
        f'  <rect x="{x}" y="{y + header_h - 5}" width="{w}" height="5" fill="{accent}"/>'
    )
    parts.append(
        f'  <text x="{x + 10}" y="{y + 16}" class="hdr">{escape(header)}</text>'
    )
    add_lines(parts, x + 10, y + header_h + 16, lines, cls="body", line_h=14.5)


def fig01_plumbing_supply_dwv_ptrap() -> str:
    w, h = 720, 390
    p: list[str] = []
    p.append(f'  <text x="20" y="28" class="title">Home Plumbing Anatomy: Pressurized Supply vs. Gravity DWV &amp; P-Trap</text>')
    p.append(f'  <text x="20" y="45" class="subtitle">Two completely separate pipe networks: pressurized fresh water in (40-80 psi) and gravity-fed wastewater out.</text>')

    # Left Panel: Pressurized Supply System
    p.append(f'  <rect x="20" y="60" width="330" height="310" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    p.append(f'  <rect x="20" y="60" width="330" height="24" rx="6" fill="{BLUE}"/>')
    p.append(f'  <rect x="20" y="79" width="330" height="5" fill="{BLUE}"/>')
    p.append(f'  <text x="32" y="76" class="hdr">1. Pressurized Supply (PEX / Copper / CPVC)</text>')

    # Street main -> Main Shutoff -> Cold Split -> Water Heater -> Hot & Cold to Fixture
    p.append(f'  <rect x="34" y="102" width="90" height="34" rx="5" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.3"/>')
    add_lines(p, 79, 117, ["City Main /", "Well Pump"], cls="sm", line_h=12, anchor="middle", fill=INK, weight="700")

    p.append(f'  <line x1="124" y1="119" x2="158" y2="119" stroke="{BLUE}" stroke-width="3" marker-end="url(#arrowBlue)"/>')

    # Main Shutoff Valve (Highlighted!)
    p.append(f'  <rect x="162" y="96" width="112" height="46" rx="5" fill="{RED_BG}" stroke="{RED}" stroke-width="1.8"/>')
    add_lines(p, 218, 113, ["MAIN SHUTOFF", "1/4-Turn Ball Valve", "(TAG THIS FIRST!)"], cls="sm", line_h=12, anchor="middle", fill=RED, weight="700")

    # Cold trunk going down and right
    p.append(f'  <path d="M 218 142 L 218 178 L 88 178 L 88 212" fill="none" stroke="{BLUE}" stroke-width="3" marker-end="url(#arrowBlue)"/>')
    p.append(f'  <path d="M 218 178 L 280 178 L 280 264" fill="none" stroke="{BLUE}" stroke-width="3" marker-end="url(#arrowBlue)"/>')
    p.append(f'  <text x="150" y="172" class="sm" text-anchor="middle" fill="{BLUE}" font-weight="700">Cold Supply (50-60 psi)</text>')

    # Water Heater box
    p.append(f'  <rect x="44" y="216" width="94" height="66" rx="6" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.5"/>')
    add_lines(p, 91, 234, ["Water Heater", "Set ~120 F", "Anode + T&P", "Valve"], cls="sm", line_h=13, anchor="middle", fill=INK, weight="700")

    # Hot line from Water Heater to Fixture
    p.append(f'  <path d="M 138 249 L 236 249 L 236 264" fill="none" stroke="{RED}" stroke-width="3" marker-end="url(#arrowRed)"/>')
    p.append(f'  <text x="188" y="242" class="sm" text-anchor="middle" fill="{RED}" font-weight="700">Hot Line</text>')

    # Angle Stops + Sink Fixture
    p.append(f'  <rect x="200" y="268" width="128" height="44" rx="5" fill="#ffffff" stroke="{SLATE}" stroke-width="1.4"/>')
    add_lines(p, 264, 285, ["Fixture Angle Stops", "(Hot Left / Cold Right)", "-> Faucet or Toilet"], cls="sm", line_h=12, anchor="middle", fill=INK, weight="700")

    add_lines(p, 34, 330, [
        "Emergency rule: Close fixture angle stop for a single",
        "leak; close MAIN SHUTOFF for any burst pipe."
    ], cls="sm", line_h=13.5, fill=SLATE)

    # Right Panel: DWV & P-Trap Cutaway
    p.append(f'  <rect x="366" y="60" width="334" height="310" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    p.append(f'  <rect x="366" y="60" width="334" height="24" rx="6" fill="{GREEN}"/>')
    p.append(f'  <rect x="366" y="79" width="334" height="5" fill="{GREEN}"/>')
    p.append(f'  <text x="378" y="76" class="hdr">2. Gravity DWV &amp; Why the P-Trap Matters</text>')

    # Sink Basin
    p.append(f'  <path d="M 390 112 L 486 112 L 474 144 L 402 144 Z" fill="#ffffff" stroke="{SLATE}" stroke-width="2"/>')
    p.append(f'  <text x="438" y="132" class="lbl" text-anchor="middle">Sink Basin</text>')

    # Tailpiece down into P-Trap U-bend
    p.append(f'  <path d="M 432 144 L 432 232 C 432 272 508 272 508 232 L 508 198 L 598 198" fill="none" stroke="{SLATE}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'  <path d="M 432 144 L 432 232 C 432 272 508 272 508 232 L 508 198 L 598 198" fill="none" stroke="#ffffff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')

    # Water seal inside P-trap bottom
    p.append(f'  <path d="M 432 204 L 432 232 C 432 272 508 272 508 232 L 508 204" fill="none" stroke="{BLUE}" stroke-width="11" stroke-linecap="butt" opacity="0.65"/>')

    # Vertical Vent Stack up to roof and Drain Stack down to sewer
    p.append(f'  <line x1="604" y1="104" x2="604" y2="306" stroke="{SLATE}" stroke-width="18"/>')
    p.append(f'  <line x1="604" y1="104" x2="604" y2="306" stroke="#ffffff" stroke-width="12"/>')

    # Roof Vent label & arrow up
    p.append(f'  <line x1="604" y1="145" x2="604" y2="108" stroke="{GREEN}" stroke-width="2.5" marker-end="url(#arrowGreen)"/>')
    add_lines(p, 650, 114, ["Vent Stack", "to Roof", "(equalizes", "air pressure)"], cls="sm", line_h=12, anchor="middle", fill=GREEN, weight="700")

    # Sewer Gas Blocked visual
    p.append(f'  <line x1="572" y1="198" x2="528" y2="198" stroke="{RED}" stroke-width="2.2" stroke-dasharray="4,3" marker-end="url(#arrowRed)"/>')
    add_lines(p, 550, 173, ["Sewer gas", "BLOCKED!"], cls="sm", line_h=11.5, anchor="middle", fill=RED, weight="700")

    # Down to sewer main
    p.append(f'  <line x1="604" y1="252" x2="604" y2="298" stroke="{SLATE}" stroke-width="2.5" marker-end="url(#arrowSlate)"/>')
    add_lines(p, 652, 276, ["To Main", "Sewer /", "Septic"], cls="sm", line_h=12, anchor="middle", fill=INK, weight="700")

    # Water seal callout box
    p.append(f'  <rect x="382" y="282" width="186" height="44" rx="5" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.3"/>')
    add_lines(p, 475, 299, ["P-Trap Water Seal (~2-4 in)", "Holds clean water to block", "toxic/smelly sewer gases"], cls="sm", line_h=12, anchor="middle", fill=INK, weight="700")
    p.append(f'  <line x1="470" y1="282" x2="470" y2="264" stroke="{BLUE}" stroke-width="1.5" marker-end="url(#arrowBlue)"/>')

    add_lines(p, 380, 342, [
        "Tip: Dry traps in unused guest drains smell like sewer.",
        "Run water 15 seconds monthly to refill the water seal."
    ], cls="sm", line_h=13.5, fill=SLATE)

    return svg_wrap(w, h, "\n".join(p))


def fig02_split_phase_panel_and_gfci() -> str:
    w, h = 720, 395
    p: list[str] = []
    p.append(f'  <text x="20" y="28" class="title">North American 120V/240V Split-Phase Power &amp; How a GFCI Protects You</text>')
    p.append(f'  <text x="20" y="45" class="subtitle">Two 120V hot legs (180 deg out of phase) plus neutral &amp; ground; GFCIs cut power in ~25 ms at 4-6 mA leakage.</text>')

    # Left side: Split-phase panel diagram
    p.append(f'  <rect x="20" y="60" width="335" height="315" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    p.append(f'  <rect x="20" y="60" width="335" height="24" rx="6" fill="{INK}"/>')
    p.append(f'  <rect x="20" y="79" width="335" height="5" fill="{INK}"/>')
    p.append(f'  <text x="32" y="76" class="hdr">1. Split-Phase Panel (120V &amp; 240V)</text>')

    # Incoming service lines
    p.append(f'  <rect x="34" y="98" width="120" height="72" rx="5" fill="#ffffff" stroke="{SLATE}" stroke-width="1.3"/>')
    add_lines(p, 94, 114, ["Utility Transformer", "L1 (Black): +120V", "N (White): 0V", "L2 (Red): -120V"], cls="sm", line_h=13.5, anchor="middle", fill=INK, weight="700")

    # Bus bars in breaker panel
    p.append(f'  <rect x="184" y="98" width="156" height="176" rx="5" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>')
    p.append(f'  <text x="262" y="114" class="lbl" text-anchor="middle">Main Breaker Panel</text>')

    # L1, L2, Neutral/Ground bars
    p.append(f'  <line x1="154" y1="126" x2="210" y2="126" stroke="{INK}" stroke-width="2.8"/>')
    p.append(f'  <line x1="154" y1="140" x2="316" y2="140" stroke="{SLATE}" stroke-width="2.2" stroke-dasharray="4,2"/>')
    p.append(f'  <line x1="154" y1="154" x2="232" y2="154" stroke="{RED}" stroke-width="2.8"/>')

    # Vertical buses
    p.append(f'  <rect x="208" y="124" width="10" height="134" fill="{INK}" rx="2"/>')
    p.append(f'  <rect x="230" y="124" width="10" height="134" fill="{RED}" rx="2"/>')
    p.append(f'  <rect x="314" y="136" width="10" height="122" fill="{GREEN}" opacity="0.7" rx="2"/>')

    p.append(f'  <text x="213" y="268" class="sm" text-anchor="middle" font-weight="700">L1</text>')
    p.append(f'  <text x="235" y="268" class="sm" text-anchor="middle" fill="{RED}" font-weight="700">L2</text>')
    p.append(f'  <text x="319" y="268" class="sm" text-anchor="middle" fill="{GREEN}" font-weight="700">N/G</text>')

    # Single-pole 120V breaker box
    p.append(f'  <rect x="248" y="150" width="58" height="44" rx="4" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.3"/>')
    add_lines(p, 277, 164, ["1-Pole", "120V", "15A/20A"], cls="sm", line_h=12, anchor="middle", fill=BLUE, weight="700")

    # Double-pole 240V breaker box
    p.append(f'  <rect x="248" y="202" width="58" height="52" rx="4" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.3"/>')
    add_lines(p, 277, 216, ["2-Pole", "240V", "EV/Dryer", "30A-50A"], cls="sm", line_h=11, anchor="middle", fill=AMBER, weight="700")

    # Wire color legend box
    p.append(f'  <rect x="34" y="186" width="136" height="88" rx="5" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.2"/>')
    add_lines(p, 42, 204, ["Wire Colors (US):", "Black / Red = HOT", "White = Neutral", "Bare / Green = Ground", "See NEC 80% below"], cls="sm", line_h=14.5, fill=INK, weight="700")

    p.append(f'  <rect x="34" y="286" width="306" height="76" rx="5" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.2"/>')
    add_lines(p, 44, 303, [
        "15A / 120V circuit -> 1,800 W peak | 1,440 W continuous (12A)",
        "20A / 120V circuit -> 2,400 W peak | 1,920 W continuous (16A)",
        "NEVER remove the main panel dead-front cover as a DIYer:",
        "service lugs stay energized even with the main breaker OFF."
    ], cls="sm", line_h=14.5, fill=INK)

    # Right side: GFCI Imbalance Mechanism
    p.append(f'  <rect x="369" y="60" width="331" height="315" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    p.append(f'  <rect x="369" y="60" width="331" height="24" rx="6" fill="{RED}"/>')
    p.append(f'  <rect x="369" y="79" width="331" height="5" fill="{RED}"/>')
    p.append(f'  <text x="381" y="76" class="hdr">2. How a GFCI Trips on Ground Faults (4-6 mA)</text>')

    # Normal case
    p.append(f'  <rect x="383" y="96" width="303" height="88" rx="5" fill="{GREEN_BG}" stroke="{GREEN}" stroke-width="1.3"/>')
    p.append(f'  <text x="394" y="113" class="lbl" fill="{GREEN}">Normal Operation: Hot Current = Neutral Current</text>')
    p.append(f'  <line x1="396" y1="136" x2="582" y2="136" stroke="{INK}" stroke-width="2.5" marker-end="url(#arrowSlate)"/>')
    p.append(f'  <text x="488" y="130" class="sm" text-anchor="middle" font-weight="700">Hot IN: 10.000 A</text>')
    p.append(f'  <line x1="582" y1="158" x2="396" y2="158" stroke="{BLUE}" stroke-width="2.5" marker-end="url(#arrowBlue)"/>')
    p.append(f'  <text x="394" y="175" class="sm" fill="{BLUE}" font-weight="700">Neutral OUT: 10.000 A (Diff = 0 mA -> OK)</text>')
    p.append(f'  <rect x="592" y="122" width="84" height="42" rx="5" fill="#ffffff" stroke="{GREEN}" stroke-width="1.3"/>')
    add_lines(p, 634, 140, ["Hair Dryer /", "Appliance"], cls="sm", line_h=12.5, anchor="middle", fill=INK, weight="700")

    # Fault case
    p.append(f'  <rect x="383" y="196" width="303" height="114" rx="5" fill="{RED_BG}" stroke="{RED}" stroke-width="1.4"/>')
    p.append(f'  <text x="394" y="213" class="lbl" fill="{RED}">Ground Fault: Current Leaks Through Water/Person!</text>')
    p.append(f'  <line x1="396" y1="234" x2="582" y2="234" stroke="{INK}" stroke-width="2.5" marker-end="url(#arrowSlate)"/>')
    p.append(f'  <text x="502" y="228" class="sm" text-anchor="middle" font-weight="700">Hot IN: 10.000 A</text>')
    p.append(f'  <line x1="582" y1="256" x2="396" y2="256" stroke="{BLUE}" stroke-width="2.5" marker-end="url(#arrowBlue)"/>')
    p.append(f'  <text x="506" y="271" class="sm" text-anchor="middle" fill="{BLUE}" font-weight="700">Neutral OUT: 9.994 A</text>')

    # GFCI sensor coil ring
    p.append(f'  <ellipse cx="426" cy="245" rx="9" ry="19" fill="none" stroke="{RED}" stroke-width="2.2"/>')
    p.append(f'  <text x="394" y="288" class="sm" fill="{RED}" font-weight="700">Sensor sees 6 mA missing!</text>')
    p.append(f'  <text x="394" y="301" class="sm" fill="{RED}" font-weight="700">TRIPS in ~20-30 ms</text>')

    p.append(f'  <rect x="592" y="222" width="84" height="38" rx="5" fill="#ffffff" stroke="{RED}" stroke-width="1.3"/>')
    add_lines(p, 634, 238, ["Wet Fault", "6 mA Leak"], cls="sm", line_h=12, anchor="middle", fill=RED, weight="700")
    p.append(f'  <line x1="634" y1="260" x2="634" y2="292" stroke="{RED}" stroke-width="2.2" stroke-dasharray="3,2" marker-end="url(#arrowRed)"/>')
    p.append(f'  <text x="634" y="304" class="sm" text-anchor="middle" fill="{RED}" font-weight="700">To Earth/Pipe</text>')

    # AFCI note at bottom
    p.append(f'  <rect x="383" y="320" width="303" height="44" rx="5" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="1.2"/>')
    add_lines(p, 392, 336, [
        "GFCI = stops SHOCK (wet) | AFCI = stops FIRE (arcing).",
        "Press TEST then RESET on GFCI/AFCI monthly."
    ], cls="sm", line_h=14.5, fill=INK, weight="700")

    return svg_wrap(w, h, "\n".join(p))


def fig03_tire_sidewall_and_wear_patterns() -> str:
    w, h = 720, 415
    p: list[str] = []
    p.append(f'  <text x="20" y="28" class="title">Reading a Tire Sidewall &amp; Diagnosing Tread Wear Patterns</text>')
    p.append(f'  <text x="20" y="45" class="subtitle">Always inflate to the driver door-jamb placard cold PSI (never max sidewall PSI); replace at 4/32 in wet / 2/32 in legal min.</text>')

    # Top Section: Sidewall Decoder Banner
    p.append(f'  <rect x="20" y="58" width="680" height="142" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    p.append(f'  <text x="34" y="78" class="sub">1. Sidewall Code &amp; DOT Age Decoder</text>')

    # Code pill boxes
    tokens = [
        ("225", "Width\n225 mm", BLUE, BLUE_BG, 40, 68),
        ("/", "", SLATE, "#ffffff", 112, 18),
        ("45", "Aspect Ratio\n45% of 225\n(101.3 mm)", GREEN, GREEN_BG, 134, 62),
        ("R", "Radial\nPly", SLATE, "#ffffff", 200, 38),
        ("17", "Rim Diam.\n17 inches", PURPLE, PURPLE_BG, 242, 54),
        ("91", "Load Index\n1,356 lb/tire", AMBER, AMBER_BG, 306, 54),
        ("W", "Speed\n168 mph", RED, RED_BG, 364, 44),
        ("DOT XXXX", "Plant &\nBatch", SLATE, "#ffffff", 434, 118),
        ("1425", "Build Date:\nWeek 14,\n2025", RED, RED_BG, 558, 122),
    ]
    for tok, desc, col, bg, x, bw in tokens:
        if desc:
            p.append(f'  <rect x="{x}" y="90" width="{bw}" height="34" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.5"/>')
            p.append(f'  <text x="{x + bw/2:.1f}" y="112" class="mono" font-size="14" font-weight="700" text-anchor="middle" fill="{col}">{escape(tok)}</text>')
            desc_lines = desc.split("\n")
            add_lines(p, x + bw / 2, 140, desc_lines, cls="sm", line_h=12.5, anchor="middle", fill=INK)
        else:
            p.append(f'  <text x="{x + bw/2:.1f}" y="113" class="mono" font-size="16" font-weight="700" text-anchor="middle" fill="{SLATE}">{escape(tok)}</text>')

    p.append(f'  <text x="34" y="190" class="sm" fill="{RED}" font-weight="700">Age rule: Inspect closely after 6 years; replace at 10 years max regardless of remaining tread depth.</text>')

    # Bottom Section: 4 Tread Wear Patterns
    p.append(f'  <text x="20" y="222" class="sub">2. Four Classic Tread Wear Patterns (Cross-Section View)</text>')

    patterns = [
        ("Center Wear", "Overinflated", "Too much PSI bulges\ncenter onto road.\nFix: Set door-jamb PSI.", AMBER, AMBER_BG, "center"),
        ("Both Outer Edges", "Underinflated", "Low PSI flexes shoulders\n& overheats sidewall.\nFix: Inflate & check leak.", RED, RED_BG, "edges"),
        ("One Edge Only", "Bad Alignment", "Camber or toe out of\nspec drags one shoulder.\nFix: 4-wheel alignment.", BLUE, BLUE_BG, "one_edge"),
        ("Cupping / Scallops", "Worn Shocks", "Tire bounces on road\nleaving wavy dips.\nFix: Inspect suspension.", PURPLE, PURPLE_BG, "cupping"),
    ]
    cw = 160
    gap = 13
    for idx, (title, cause, fix, col, bg, kind) in enumerate(patterns):
        x = 20 + idx * (cw + gap)
        y = 232
        p.append(f'  <rect x="{x}" y="{y}" width="{cw}" height="168" rx="6" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        p.append(f'  <rect x="{x}" y="{y}" width="{cw}" height="22" rx="6" fill="{col}"/>')
        p.append(f'  <rect x="{x}" y="{y + 17}" width="{cw}" height="5" fill="{col}"/>')
        p.append(f'  <text x="{x + cw/2:.1f}" y="{y + 15}" class="hdr" text-anchor="middle">{escape(title)}</text>')

        # Tire cross-section profile
        tx, ty = x + 22, y + 34
        tw, th = 116, 46
        # Carcass base
        p.append(f'  <rect x="{tx}" y="{ty + 22}" width="{tw}" height="22" rx="4" fill="#334155"/>')
        # 5 tread blocks with heights matching wear pattern
        if kind == "center":
            heights = [18, 12, 6, 12, 18]
            warn_idx = {2}
        elif kind == "edges":
            heights = [6, 14, 18, 14, 6]
            warn_idx = {0, 4}
        elif kind == "one_edge":
            heights = [5, 9, 13, 16, 19]
            warn_idx = {0, 1}
        else:
            heights = [17, 7, 17, 7, 17]
            warn_idx = {1, 3}

        bw = 18
        bgap = 4
        start_bx = tx + 5
        for bi, bh in enumerate(heights):
            bx = start_bx + bi * (bw + bgap)
            by = ty + 22 - bh
            bfill = col if bi in warn_idx else "#1e293b"
            p.append(f'  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="2" fill="{bfill}"/>')

        # Road line
        p.append(f'  <line x1="{tx - 6}" y1="{ty + 4}" x2="{tx + tw + 6}" y2="{ty + 4}" stroke="{MUTED}" stroke-width="1" stroke-dasharray="3,2"/>')

        p.append(f'  <text x="{x + cw/2:.1f}" y="{y + 98}" class="lbl" text-anchor="middle" fill="{col}">Cause: {escape(cause)}</text>')
        add_lines(p, x + cw / 2, y + 115, fix.split("\n"), cls="sm", line_h=13.5, anchor="middle", fill=INK)

    return svg_wrap(w, h, "\n".join(p))


def fig04_ice_four_stroke_cycle() -> str:
    w, h = 720, 390
    p: list[str] = []
    p.append(f'  <text x="20" y="28" class="title">Inside an Internal Combustion Engine: The 4-Stroke Otto Cycle</text>')
    p.append(f'  <text x="20" y="45" class="subtitle">Four piston strokes = two crankshaft revolutions = only ONE power stroke. ~65-75% of fuel energy leaves as heat.</text>')

    strokes = [
        ("1. INTAKE", BLUE, BLUE_BG, "Piston DOWN", "Intake valve OPEN\nExhaust CLOSED\nDraws 14.7:1 air/fuel\nmix into cylinder.", "down", True, False, False, 0.72),
        ("2. COMPRESSION", AMBER, AMBER_BG, "Piston UP", "Both valves CLOSED\nSqueezes mixture ~10:1\n(heats & pressurizes\nbefore ignition).", "up", False, False, False, 0.28),
        ("3. POWER", RED, RED_BG, "SPARK -> DOWN", "Both valves CLOSED\nSpark ignites mixture;\nexpanding gas pushes\npiston & spins crank!", "down_power", False, False, True, 0.56),
        ("4. EXHAUST", SLATE, LIGHT_BG, "Piston UP", "Exhaust valve OPEN\nIntake CLOSED\nPushes hot exhaust\nto catalytic converter.", "up", False, True, False, 0.34),
    ]

    cw = 162
    gap = 12
    for i, (name, col, bg, motion, desc, arrow_dir, in_open, ex_open, spark, piston_pos) in enumerate(strokes):
        x = 18 + i * (cw + gap)
        y = 60
        p.append(f'  <rect x="{x}" y="{y}" width="{cw}" height="288" rx="6" fill="{bg}" stroke="{col}" stroke-width="1.5"/>')
        p.append(f'  <rect x="{x}" y="{y}" width="{cw}" height="24" rx="6" fill="{col}"/>')
        p.append(f'  <rect x="{x}" y="{y + 19}" width="{cw}" height="5" fill="{col}"/>')
        p.append(f'  <text x="{x + cw/2:.1f}" y="{y + 16}" class="hdr" text-anchor="middle">{escape(name)}</text>')

        # Cylinder wall box
        cx = x + 36
        cy = y + 40
        cyl_w = 90
        cyl_h = 128

        # Chamber fill
        piston_y = cy + int(piston_pos * 78) + 16
        chamber_h = piston_y - cy
        if spark:
            chamber_fill = "#fecaca"
        elif i == 0:
            chamber_fill = "#dbeafe"
        elif i == 1:
            chamber_fill = "#fef3c7"
        else:
            chamber_fill = "#e2e8f0"
        p.append(f'  <rect x="{cx}" y="{cy}" width="{cyl_w}" height="{chamber_h}" fill="{chamber_fill}"/>')
        p.append(f'  <rect x="{cx}" y="{cy}" width="{cyl_w}" height="{cyl_h}" fill="none" stroke="{INK}" stroke-width="2.2"/>')

        # Intake valve (left top)
        in_drop = 10 if in_open else 0
        p.append(f'  <line x1="{cx + 22}" y1="{cy - 10}" x2="{cx + 22}" y2="{cy + in_drop}" stroke="{BLUE}" stroke-width="2.5"/>')
        p.append(f'  <line x1="{cx + 12}" y1="{cy + in_drop}" x2="{cx + 32}" y2="{cy + in_drop}" stroke="{BLUE}" stroke-width="3.5"/>')

        # Exhaust valve (right top)
        ex_drop = 10 if ex_open else 0
        p.append(f'  <line x1="{cx + 68}" y1="{cy - 10}" x2="{cx + 68}" y2="{cy + ex_drop}" stroke="{SLATE}" stroke-width="2.5"/>')
        p.append(f'  <line x1="{cx + 58}" y1="{cy + ex_drop}" x2="{cx + 78}" y2="{cy + ex_drop}" stroke="{SLATE}" stroke-width="3.5"/>')

        # Spark plug center top
        p.append(f'  <rect x="{cx + 41}" y="{cy - 11}" width="8" height="12" fill="{INK}"/>')
        if spark:
            p.append(f'  <polygon points="{cx+45},{cy+3} {cx+38},{cy+16} {cx+44},{cy+14} {cx+42},{cy+26} {cx+53},{cy+12} {cx+47},{cy+13}" fill="{RED}" stroke="{AMBER}" stroke-width="0.8"/>')

        # Piston + Connecting Rod
        p.append(f'  <rect x="{cx + 3}" y="{piston_y}" width="{cyl_w - 6}" height="24" rx="2" fill="#475569" stroke="{INK}" stroke-width="1.2"/>')
        p.append(f'  <line x1="{cx + 6}" y1="{piston_y + 5}" x2="{cx + cyl_w - 6}" y2="{piston_y + 5}" stroke="#cbd5e1" stroke-width="1.5"/>')
        p.append(f'  <line x1="{cx + 6}" y1="{piston_y + 10}" x2="{cx + cyl_w - 6}" y2="{piston_y + 10}" stroke="#cbd5e1" stroke-width="1.5"/>')
        p.append(f'  <line x1="{cx + cyl_w/2:.1f}" y1="{piston_y + 24}" x2="{cx + cyl_w/2:.1f}" y2="{cy + cyl_h + 14}" stroke="#334155" stroke-width="4.5" stroke-linecap="round"/>')
        p.append(f'  <circle cx="{cx + cyl_w/2:.1f}" cy="{cy + cyl_h + 14}" r="7" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')

        # Motion arrow inside side margin
        if arrow_dir in ("down", "down_power"):
            ac = RED if arrow_dir == "down_power" else BLUE
            mk = "arrowRed" if arrow_dir == "down_power" else "arrowBlue"
            p.append(f'  <line x1="{x + 18}" y1="{cy + 42}" x2="{x + 18}" y2="{cy + 90}" stroke="{ac}" stroke-width="2.5" marker-end="url(#{mk})"/>')
        else:
            p.append(f'  <line x1="{x + 18}" y1="{cy + 90}" x2="{x + 18}" y2="{cy + 42}" stroke="{col}" stroke-width="2.5" marker-end="url(#arrowSlate)"/>')

        p.append(f'  <text x="{x + cw/2:.1f}" y="{y + 206}" class="lbl" text-anchor="middle" fill="{col}">{escape(motion)}</text>')
        add_lines(p, x + cw / 2, y + 224, desc.split("\n"), cls="sm", line_h=13.5, anchor="middle", fill=INK)

    # Bottom summary strip
    p.append(f'  <rect x="18" y="356" width="684" height="24" rx="4" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1"/>')
    p.append(f'  <text x="360" y="372" class="sm" text-anchor="middle" fill="{INK}" font-weight="700">Why ICE needs oil, coolant &amp; multi-speed gears: 100+ hot sliding metal parts + narrow usable RPM band (1,500-6,000 RPM).</text>')

    return svg_wrap(w, h, "\n".join(p))


def fig05_ev_drivetrain_and_regen_flow() -> str:
    w, h = 720, 390
    p: list[str] = []
    p.append(f'  <text x="20" y="28" class="title">Electric Vehicle (EV) Drivetrain &amp; Bidirectional Regenerative Power Flow</text>')
    p.append(f'  <text x="20" y="45" class="subtitle">Fewer than 20 drivetrain moving parts: battery DC -&gt; inverter 3-phase AC -&gt; motor -&gt; 9:1 single-speed gear -&gt; wheels.</text>')

    # Main HV architecture row
    # 1. Charge Port (J3400/NACS)
    p.append(f'  <rect x="20" y="88" width="112" height="92" rx="6" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.5"/>')
    add_lines(p, 76, 108, ["Charge Port", "SAE J3400", "(NACS) / CCS", "", "AC -> Onboard", "DC -> Direct HV"], cls="sm", line_h=12.5, anchor="middle", fill=INK, weight="700")

    # Arrow Charge Port -> HV Battery
    p.append(f'  <line x1="132" y1="134" x2="158" y2="134" stroke="{ORANGE}" stroke-width="3.2" marker-end="url(#arrowOrange)"/>')

    # 2. High-Voltage Traction Battery
    p.append(f'  <rect x="162" y="72" width="150" height="124" rx="6" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2.2"/>')
    p.append(f'  <rect x="162" y="72" width="150" height="22" rx="6" fill="{ORANGE}"/>')
    p.append(f'  <rect x="162" y="89" width="150" height="5" fill="{ORANGE}"/>')
    p.append(f'  <text x="237" y="87" class="hdr" text-anchor="middle">HV Traction Battery</text>')
    add_lines(p, 237, 111, [
        "400V - 800V DC",
        "NMC or LFP Cells",
        "BMS + Liquid Thermal",
        "Management Loop",
        "ORANGE HV CABLES:",
        "PRO-ONLY (NO DIY!)"
    ], cls="sm", line_h=13.5, anchor="middle", fill=INK, weight="700")

    # Bidirectional arrows Battery <-> Inverter
    p.append(f'  <line x1="312" y1="118" x2="354" y2="118" stroke="{BLUE}" stroke-width="3" marker-end="url(#arrowBlue)"/>')
    p.append(f'  <text x="333" y="111" class="sm" text-anchor="middle" fill="{BLUE}" font-weight="700">Drive</text>')
    p.append(f'  <line x1="354" y1="150" x2="312" y2="150" stroke="{GREEN}" stroke-width="3" marker-end="url(#arrowGreen)"/>')
    p.append(f'  <text x="333" y="164" class="sm" text-anchor="middle" fill="{GREEN}" font-weight="700">Regen</text>')

    # 3. Power Inverter
    p.append(f'  <rect x="358" y="82" width="118" height="104" rx="6" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="1.6"/>')
    p.append(f'  <rect x="358" y="82" width="118" height="22" rx="6" fill="{PURPLE}"/>')
    p.append(f'  <rect x="358" y="99" width="118" height="5" fill="{PURPLE}"/>')
    p.append(f'  <text x="417" y="97" class="hdr" text-anchor="middle">Inverter</text>')
    add_lines(p, 417, 120, [
        "DC <-> 3-Phase AC",
        "IGBT / SiC Switches",
        "Controls Motor",
        "Speed & Torque",
        "Directly"
    ], cls="sm", line_h=13, anchor="middle", fill=INK, weight="700")

    # Bidirectional arrows Inverter <-> Motor
    p.append(f'  <line x1="476" y1="118" x2="508" y2="118" stroke="{BLUE}" stroke-width="3" marker-end="url(#arrowBlue)"/>')
    p.append(f'  <line x1="508" y1="150" x2="476" y2="150" stroke="{GREEN}" stroke-width="3" marker-end="url(#arrowGreen)"/>')

    # 4. Traction Motor + 9:1 Reduction Gearbox
    p.append(f'  <rect x="512" y="72" width="188" height="124" rx="6" fill="{GREEN_BG}" stroke="{GREEN}" stroke-width="1.6"/>')
    p.append(f'  <rect x="512" y="72" width="188" height="22" rx="6" fill="{GREEN}"/>')
    p.append(f'  <rect x="512" y="89" width="188" height="5" fill="{GREEN}"/>')
    p.append(f'  <text x="606" y="87" class="hdr" text-anchor="middle">Motor + 9:1 Reduction Gear</text>')
    add_lines(p, 606, 111, [
        "PMSM or AC Induction Motor",
        "Instant Peak Torque @ 0 RPM",
        "Single Fixed Gear (~8:1-10:1)",
        "0 - 120+ mph (No Shifting!)",
        "Reverses polarity for Reverse",
        "Acts as Generator on Braking"
    ], cls="sm", line_h=13.5, anchor="middle", fill=INK, weight="700")

    # DC-DC Converter & 12V Aux Battery Branch underneath HV Battery
    p.append(f'  <line x1="237" y1="196" x2="237" y2="232" stroke="{AMBER}" stroke-width="2.5" marker-end="url(#arrowAmber)"/>')
    p.append(f'  <rect x="162" y="236" width="150" height="62" rx="6" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.4"/>')
    add_lines(p, 237, 253, ["DC-DC Converter", "(Replaces Alternator)", "400V-800V -> 12V"], cls="sm", line_h=13, anchor="middle", fill=INK, weight="700")

    p.append(f'  <line x1="312" y1="267" x2="354" y2="267" stroke="{AMBER}" stroke-width="2.5" marker-end="url(#arrowAmber)"/>')
    p.append(f'  <rect x="358" y="236" width="150" height="62" rx="6" fill="#ffffff" stroke="{SLATE}" stroke-width="1.4"/>')
    add_lines(p, 433, 253, ["12V Aux Battery", "Powers Locks, Screens,", "HV Contactors & Lights"], cls="sm", line_h=13, anchor="middle", fill=INK, weight="700")

    # Wheels + Hydraulic Brakes box
    p.append(f'  <line x1="606" y1="196" x2="606" y2="232" stroke="{SLATE}" stroke-width="2.8" marker-end="url(#arrowSlate)"/>')
    p.append(f'  <rect x="526" y="236" width="174" height="62" rx="6" fill="{LIGHT_BG}" stroke="{INK}" stroke-width="1.4"/>')
    add_lines(p, 613, 253, ["Drive Axles & Wheels", "+ Hydraulic Friction Brakes", "(Backup / Hard Stops)"], cls="sm", line_h=13, anchor="middle", fill=INK, weight="700")

    # Safety & Legend Box at Bottom
    p.append(f'  <rect x="20" y="314" width="680" height="62" rx="6" fill="{RED_BG}" stroke="{RED}" stroke-width="1.4"/>')
    add_lines(p, 32, 331, [
        "ISO 6469-3 / SAE J1673 High-Voltage Rule: Bright ORANGE cables carry 400V-800V DC (lethal shock & arc-flash hazard).",
        "DIY-safe on an EV: tires, wiper blades, washer fluid, cabin air filter, and checking 12V battery health.",
        "Pro-only on an EV: anything orange, traction battery cooling loops, inverter, charge-port internals, and HV contactors."
    ], cls="sm", line_h=14.5, fill=INK, weight="700")

    return svg_wrap(w, h, "\n".join(p))


def fig06_ice_vs_ev_torque_and_efficiency() -> str:
    w, h = 720, 395
    p: list[str] = []
    p.append(f'  <text x="20" y="28" class="title">ICE vs. EV by the Numbers: Torque Curves &amp; Real-World Energy Efficiency</text>')
    p.append(f'  <text x="20" y="45" class="subtitle">Why EVs launch instantly with one gear while gas engines need multi-speed transmissions and lose ~70-75% as heat.</text>')

    # Left Chart: Torque vs. RPM
    p.append(f'  <rect x="20" y="60" width="336" height="315" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    p.append(f'  <text x="34" y="82" class="sub">1. Torque vs. Speed (Normalized Curve)</text>')

    # Plot axes
    ox, oy = 68, 286
    pw, ph = 264, 180
    p.append(f'  <line x1="{ox}" y1="{oy}" x2="{ox + pw}" y2="{oy}" stroke="{INK}" stroke-width="1.6"/>')
    p.append(f'  <line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy - ph}" stroke="{INK}" stroke-width="1.6"/>')

    # Grid lines
    for frac, lbl in [(0.25, "75"), (0.5, "150"), (0.75, "225"), (1.0, "300")]:
        gy = oy - frac * ph
        p.append(f'  <line x1="{ox}" y1="{gy:.1f}" x2="{ox + pw}" y2="{gy:.1f}" stroke="{BORDER}" stroke-width="0.8" stroke-dasharray="3,3"/>')
        p.append(f'  <text x="{ox - 8}" y="{gy + 3.5:.1f}" class="sm" text-anchor="end">{lbl}</text>')

    p.append(f'  <text x="30" y="{oy - ph/2:.1f}" class="sm" text-anchor="middle" transform="rotate(-90 30 {oy - ph/2:.1f})" font-weight="700">Torque (lb-ft)</text>')

    # X axis labels (RPM / Speed)
    for frac, lbl in [(0.0, "0"), (0.25, "2.5k"), (0.5, "5.0k"), (0.75, "7.5k"), (1.0, "10k")]:
        gx = ox + frac * pw
        p.append(f'  <line x1="{gx:.1f}" y1="{oy}" x2="{gx:.1f}" y2="{oy + 5}" stroke="{INK}" stroke-width="1.2"/>')
        p.append(f'  <text x="{gx:.1f}" y="{oy + 17}" class="sm" text-anchor="middle">{lbl}</text>')
    p.append(f'  <text x="{ox + pw/2:.1f}" y="{oy + 32}" class="sm" text-anchor="middle" font-weight="700">Motor / Engine Speed (RPM)</text>')

    # EV Torque Curve: Instant 260 lb-ft from 0 to 4,500 RPM, then constant-power hyperbola tapering to ~125 at 10k
    ev_pts = [
        (0.0, 260), (0.15, 260), (0.30, 260), (0.45, 260),
        (0.55, 218), (0.65, 186), (0.75, 162), (0.90, 140), (1.0, 126)
    ]
    ev_path = " ".join(
        f"{'M' if idx == 0 else 'L'} {ox + fx * pw:.1f} {oy - (tq / 300.0) * ph:.1f}"
        for idx, (fx, tq) in enumerate(ev_pts)
    )
    p.append(f'  <path d="{ev_path}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    p.append(f'  <circle cx="{ox}" cy="{oy - (260/300)*ph:.1f}" r="4.5" fill="{BLUE}"/>')
    p.append(f'  <text x="{ox + 12}" y="{oy - (260/300)*ph - 8:.1f}" class="sm" fill="{BLUE}" font-weight="700">EV: 260 lb-ft @ 0 RPM!</text>')

    # ICE Torque Curve: Idles at ~800 RPM (0.08), rises to 150 lb-ft peak at 4,400 RPM (0.44), drops to redline 6,500 RPM (0.65)
    ice_pts = [
        (0.08, 70), (0.15, 95), (0.20, 110), (0.32, 134),
        (0.44, 150), (0.55, 148), (0.60, 145), (0.65, 130)
    ]
    ice_path = " ".join(
        f"{'M' if idx == 0 else 'L'} {ox + fx * pw:.1f} {oy - (tq / 300.0) * ph:.1f}"
        for idx, (fx, tq) in enumerate(ice_pts)
    )
    p.append(f'  <path d="{ice_path}" fill="none" stroke="{RED}" stroke-width="3"/>')
    p.append(f'  <circle cx="{ox + 0.44*pw:.1f}" cy="{oy - (150/300)*ph:.1f}" r="4.5" fill="{RED}"/>')
    p.append(f'  <text x="{ox + 0.44*pw + 8:.1f}" y="{oy - (150/300)*ph + 18:.1f}" class="sm" fill="{RED}" font-weight="700">ICE Peak: 150 @ 4.4k</text>')
    p.append(f'  <text x="{ox + 0.65*pw + 4:.1f}" y="{oy - (130/300)*ph + 26:.1f}" class="sm" fill="{RED}">Redline 6.5k</text>')

    add_lines(p, 34, 340, [
        "ICE stalls at 0 RPM & peaks narrowly -> needs 6-10 gears.",
        "EV holds peak torque from 0 RPM -> 1 fixed gear suffices."
    ], cls="sm", line_h=13.5, fill=SLATE)

    # Right Chart: Where the Energy Goes (DOE/EPA)
    p.append(f'  <rect x="368" y="60" width="332" height="315" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    p.append(f'  <text x="382" y="82" class="sub">2. Where 100% of Onboard Energy Goes (DOE/EPA)</text>')

    # ICE Stacked Horizontal Bar
    p.append(f'  <text x="382" y="112" class="lbl" fill="{RED}">Gasoline Sedan (Tank-to-Wheel)</text>')
    bx, by, bw, bh = 382, 120, 300, 38
    # 25% to wheels, 55% exhaust/radiator heat, 20% friction/pumping/idling
    w1, w2, w3 = int(bw * 0.25), int(bw * 0.55), bw - int(bw * 0.25) - int(bw * 0.55)
    p.append(f'  <rect x="{bx}" y="{by}" width="{w1}" height="{bh}" fill="{GREEN}"/>')
    p.append(f'  <rect x="{bx + w1}" y="{by}" width="{w2}" height="{bh}" fill="{RED}"/>')
    p.append(f'  <rect x="{bx + w1 + w2}" y="{by}" width="{w3}" height="{bh}" fill="{AMBER}"/>')
    p.append(f'  <text x="{bx + w1/2:.1f}" y="{by + 23}" class="hdr" text-anchor="middle">~25%</text>')
    p.append(f'  <text x="{bx + w1 + w2/2:.1f}" y="{by + 23}" class="hdr" text-anchor="middle">~55% Heat</text>')
    p.append(f'  <text x="{bx + w1 + w2 + w3/2:.1f}" y="{by + 23}" class="hdr" text-anchor="middle">20%</text>')
    p.append(f'  <text x="{bx}" y="{by + 52}" class="sm" fill="{SLATE}">Green: Wheels (12-30%) | Red: Heat | Amber: Friction/Idle</text>')

    # EV Stacked Horizontal Bar
    p.append(f'  <text x="382" y="200" class="lbl" fill="{BLUE}">Electric Crossover (Battery-to-Wheel)</text>')
    by2 = 208
    ew1, ew2 = int(bw * 0.85), bw - int(bw * 0.85)
    p.append(f'  <rect x="{bx}" y="{by2}" width="{ew1}" height="{bh}" fill="{BLUE}"/>')
    p.append(f'  <rect x="{bx + ew1}" y="{by2}" width="{ew2}" height="{bh}" fill="{AMBER}"/>')
    p.append(f'  <text x="{bx + ew1/2:.1f}" y="{by2 + 23}" class="hdr" text-anchor="middle">~85% Drivetrain (87-91% w/ Regen)</text>')
    p.append(f'  <text x="{bx + ew1 + ew2/2:.1f}" y="{by2 + 23}" class="hdr" text-anchor="middle">15%</text>')
    p.append(f'  <text x="{bx}" y="{by2 + 52}" class="sm" fill="{SLATE}">Blue: Propulsion + Regen recovery | Amber: Inverter/motor losses</text>')

    # Cost Per 12,000 Miles Summary Box
    p.append(f'  <rect x="382" y="278" width="302" height="82" rx="5" fill="#ffffff" stroke="{BLUE}" stroke-width="1.3"/>')
    add_lines(p, 392, 295, [
        "12,000 Miles/Year Energy Cost (Verified):",
        "Gas (32 MPG @ $3.50/gal):       $1,313/yr ($0.11/mi)",
        "EV Home L2 (@ $0.16/kWh):         $610/yr ($0.05/mi)",
        "EV Public DCFC (@ $0.48/kWh):   $1,829/yr ($0.15/mi)"
    ], cls="sm", line_h=15.5, fill=INK, weight="700")

    return svg_wrap(w, h, "\n".join(p))


def fig07_diy_vs_pro_decision_matrix() -> str:
    w, h = 720, 400
    p: list[str] = []
    p.append(f'  <text x="20" y="28" class="title">The "Pro Enough" DIY vs. Call-a-Pro Risk Matrix</text>')
    p.append(f'  <text x="20" y="45" class="subtitle">Before grabbing a wrench, classify the job by failure consequence: nuisance, costly damage, or life-safety hazard.</text>')

    # Three-column visual tier cards
    card(
        p, 20, 62, 218, 260,
        "GREEN: Safe Beginner DIY",
        [
            "Low consequence if done",
            "slowly; huge savings:",
            "",
            "- Swap HVAC air filters",
            "- Rebuild running toilet",
            "- Clean sink P-trap / auger",
            "- Replace faucet aerator",
            "- Test/replace smoke & CO",
            "- Check tire PSI & tread",
            "- Change wipers & filters",
            "- Read OBD-II fault codes",
            "- Oil change (w/ jack stands)",
            "- Swap 12V battery / jump"
        ],
        accent=GREEN, bg=GREEN_BG
    )

    card(
        p, 251, 62, 218, 260,
        "AMBER: Research & Verify",
        [
            "Doable once confident, ONLY",
            "with right tools & safety:",
            "",
            "- Like-for-like GFCI / switch",
            "  (MUST do Live-Dead-Live!)",
            "- Replace light fixture",
            "- Flush tank water heater",
            "- Replace faucet cartridge",
            "- Clean rigid dryer vent",
            "- Brake pad/rotor swap",
            "  (verified torque & bedding)",
            "- Rotate tires w/ torque",
            "  wrench & EV jack pucks"
        ],
        accent=AMBER, bg=AMBER_BG
    )

    card(
        p, 482, 62, 218, 260,
        "RED: Hard Stop (PRO ONLY)",
        [
            "Life-safety, code, or high-",
            "energy hazards. NEVER DIY:",
            "",
            "- Main breaker panel guts",
            "- New circuits / subpanels",
            "- Aluminum / knob-&-tube",
            "- Natural gas pipes/leaks",
            "  (EVACUATE -> call 911!)",
            "- HVAC refrigerant (EPA 608)",
            "- Structural load walls",
            "- EV ORANGE HV cables",
            "  (400V-800V DC = lethal)",
            "- Steering / airbag repairs"
        ],
        accent=RED, bg=RED_BG
    )

    # Bottom golden rule banner
    p.append(f'  <rect x="20" y="334" width="680" height="50" rx="6" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.4"/>')
    add_lines(p, 360, 353, [
        "The Golden Rule: If a mistake could cause electrocution, fire, gas explosion, carbon monoxide poisoning,",
        "hidden water rot, or loss of vehicle control at 70 mph -- stop, stabilize safely, and hire a licensed pro."
    ], cls="body", line_h=15.5, anchor="middle", fill=INK, weight="700")

    return svg_wrap(w, h, "\n".join(p))


def main() -> None:
    figs = {
        "fig01_plumbing_supply_dwv_ptrap.svg": fig01_plumbing_supply_dwv_ptrap,
        "fig02_split_phase_panel_and_gfci.svg": fig02_split_phase_panel_and_gfci,
        "fig03_tire_sidewall_and_wear_patterns.svg": fig03_tire_sidewall_and_wear_patterns,
        "fig04_ice_four_stroke_cycle.svg": fig04_ice_four_stroke_cycle,
        "fig05_ev_drivetrain_and_regen_flow.svg": fig05_ev_drivetrain_and_regen_flow,
        "fig06_ice_vs_ev_torque_and_efficiency.svg": fig06_ice_vs_ev_torque_and_efficiency,
        "fig07_diy_vs_pro_decision_matrix.svg": fig07_diy_vs_pro_decision_matrix,
    }
    for name, fn in figs.items():
        svg = fn()
        ET.fromstring(svg)  # Validate strict XML syntax
        path = OUT / name
        path.write_text(svg, encoding="utf-8")
        print(f"Wrote & validated {path.name} ({len(svg):,} bytes)")


if __name__ == "__main__":
    main()

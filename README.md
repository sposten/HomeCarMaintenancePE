# HomeCarMaintenancePE — The "Pro Enough" Guide to Home & Car Maintenance

A friendly, zero-gatekeeping, safety-first guide to everyday home systems, vehicle care, and how internal combustion engines (ICE) and electric vehicle (EV) powertrains actually work—so you can handle high-return preventive maintenance with confidence and know exactly when to call a licensed professional.

## Files in This Repository

- **[`pro-enough-home-car-maintenance-guide.md`](pro-enough-home-car-maintenance-guide.md)** — Full Markdown source (34 sections across 6 parts, 4 appendices, 7 custom SVG figures, 7 Mermaid diagrams, and 10 hands-on Try It Yourself exercises).
- **[`pro-enough-home-car-maintenance-guide.html`](pro-enough-home-car-maintenance-guide.html)** — Standalone, offline, print-ready HTML handout (all SVG figures and diagrams inlined).
- **[`pro-enough-home-car-maintenance-guide.pdf`](pro-enough-home-car-maintenance-guide.pdf)** — Ready-to-share Letter-size PDF version.
- **[`figures/`](figures/)** — 7 custom vector SVG illustrations plus [`make_figures.py`](figures/make_figures.py) to regenerate them.
- **[`code/`](code/)** — Runnable pure-Python verification lab ([`maintenance_calc.py`](code/maintenance_calc.py)) checking NEC 80% continuous circuit loads, tire sidewall & speedometer error math, torque/horsepower physics, ICE vs. EV energy efficiency & annual charging costs, 5-year routine maintenance totals, and Maya's Year-1 budget.

## What's Inside

1. **Part 1: The Maintenance Mindset & Essential Toolbelt (§1–§5)** — Why preventive maintenance beats emergency repairs, building a buy-once home starter toolbelt (Phillips vs. Pozidriv vs. Torx vs. Robertson, NCVT, GFCI tester, multimeter), building a safety-first car trunk & garage kit (floor jack + rated jack stands, wheel chocks, torque wrench, \$25 OBD-II scanner), reading appliance nameplates & torque specs, and the Green/Amber/Red DIY vs. Call-a-Pro Risk Matrix.
2. **Part 2: Home Plumbing, Electrical Safety & Everyday House Systems (§6–§12)** — Pressurized supply vs. gravity DWV & P-trap water seals, tagging shutoff valves, safe DIY fixes (plungers, hand augers, P-trap cleaning, toilet rebuilds, faucet cartridges, freeze protection), water heaters (anode rods, sediment flush, 120°F scald vs. *Legionella* balance), HVAC filters, NFPA dryer vent & smoke/CO rules, North American 120V/240V split-phase power & NEC 80% circuit load math, GFCI vs. AFCI protection, **Live-Dead-Live** electrical verification & absolute hard stops, home envelope moisture checks, and when to call licensed pros or 911.
3. **Part 3: Car Maintenance Essentials — Oil, Tires, Fluids & Diagnostics (§13–§18)** — Owner's manual Normal vs. Severe service schedules, motor oil demystified (`0W-20`/`5W-30`, December 2026 **API SQ / ILSAC GF-7A & GF-7B** standards, safe DIY oil changes & free recycling), tires (sidewall codes, DOT `WWYY` age, cold door-jamb PSI, `2/32"` vs. `4/32"` tread depth, wear patterns, speedometer error math, safe flat swaps), brakes, 12V battery testing & safe jump-start sequence, under-hood fluids, dashboard warning light color hierarchy, \$25 OBD-II diagnostics, and rust/resale preservation.
4. **Part 4: Powertrains Explained — Internal Combustion Engines vs. Electric Motors (§19–§24)** — Deep, plain-English mechanical and electrical breakdown of the 4-stroke Otto cycle ICE vs. modern EV drivetrains (400V–800V NMC/LFP traction batteries, inverters, PMSM & AC induction motors, single-speed 9:1 reduction gearboxes, regenerative braking, SAE J3400/NACS charging, ISO 6469-3 orange HV cable safety), what is surprisingly similar vs. fundamentally different, hybrids (HEV & PHEV), and worked physics & 5-year cost comparisons (`code/maintenance_calc.py`).
5. **Part 5: Running Project — Maya's First-Year Home & Two-Car (ICE + EV) Maintenance Playbook (§25–§30)** — Six end-to-end chapters following Maya across 12 months with a 1998 house, a compact gas sedan, and an electric crossover: mapping shutoffs & auditing NEC loads, rebuilding a toilet & swapping a GFCI via Live-Dead-Live, a safe Saturday oil change, a seasonal EV checkup, handling a flashing `P0302` misfire and weeping 11-year-old water heater by hiring pros smartly, and a verified Year-1 calendar & financial scorecard.
6. **Part 6: Hiring Pros, Emergencies & Troubleshooting Playbook (§31–§34)** — Vetting licensed contractors & ASE mechanics, spotting upsells vs. legitimate safety repairs, emergency reflex protocols (gas leaks, burst pipes, electrical fires, highway breakdowns), seasonal Spring/Summer/Fall/Winter checklists, and a **"Something's Leaking, Clicking, or Flashing — Now What?"** troubleshooting playbook.
7. **Appendices A–D** — Printable Home & Car Maintenance Cheat Sheet, complete A–Z Glossary, Where to Learn More, and Worked Answers to all 10 Try It Yourself Exercises.

## Build

Verify all calculations, regenerate the SVG figures, and build the standalone HTML and PDF using the Pro Enough guides kit:

```bash
python3 code/maintenance_calc.py
python3 figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-home-car-maintenance-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-home-car-maintenance-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.

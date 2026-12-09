#!/usr/bin/env python3
"""Verification script for all numerical examples in:
The "Pro Enough" Guide to Home & Car Maintenance.

Pure Python 3 standard library. Run:
    python3 code/maintenance_calc.py
"""
from __future__ import annotations

import math


def section_header(title: str) -> None:
    print(f"\n{'=' * 72}")
    print(title)
    print("=" * 72)


def verify_nec_circuits() -> None:
    section_header("1. NEC 80% Continuous Load Rule (120V Branch Circuits)")
    voltage = 120.0
    for amps in (15, 20):
        peak_w = amps * voltage
        cont_a = amps * 0.80
        cont_w = cont_a * voltage
        print(
            f"  {amps:2d}A @ {voltage:.0f}V -> Peak: {peak_w:6.0f} W | "
            f"80% Continuous: {cont_a:4.1f} A / {cont_w:6.0f} W"
        )

    # Example 1: Space heater + hair dryer on 15A circuit
    heater_w = 1500.0
    dryer_w = 1200.0
    total_w = heater_w + dryer_w
    total_a = total_w / voltage
    pct_15a = (total_a / 15.0) * 100.0
    print(
        f"\n  Space heater (1,500 W) + Hair dryer (1,200 W) = {total_w:,.0f} W "
        f"({total_a:.2f} A = {pct_15a:.1f}% of 15A breaker -> TRIPS)"
    )

    # Example 2: Maya's 20A kitchen counter circuit (§25)
    microwave_w = 1200.0
    toaster_w = 900.0
    coffee_w = 150.0
    kettle_w = 1000.0
    base_w = microwave_w + toaster_w + coffee_w
    base_a = base_w / voltage
    plus_kettle_w = base_w + kettle_w
    plus_kettle_a = plus_kettle_w / voltage
    print(
        f"  Maya's 20A kitchen (microwave 1,200 + toaster 900 + coffee 150) = "
        f"{base_w:,.0f} W ({base_a:.2f} A; OK briefly, over 1,920 W continuous)"
    )
    print(
        f"  Add 1,000 W kettle -> {plus_kettle_w:,.0f} W ({plus_kettle_a:.2f} A -> TRIPS 20A breaker)"
    )

    # Example 3: Maya's 15A garage circuit with Level 1 EV charger (§25)
    ev_l1_a = 12.0
    ev_l1_w = ev_l1_a * voltage
    shop_vac_w = 600.0
    garage_total_w = ev_l1_w + shop_vac_w
    garage_total_a = garage_total_w / voltage
    print(
        f"  Maya's 15A garage: Level 1 EVSE (12A = {ev_l1_w:,.0f} W, exact 80% limit) "
        f"+ 600 W shop vac = {garage_total_w:,.0f} W ({garage_total_a:.2f} A -> TRIPS)"
    )

    # Try It Yourself (§9): 15A home office circuit
    office_loads = {"Desktop + monitors": 450, "Laser printer (fuser surge)": 800, "Desk lamp": 15}
    office_w = sum(office_loads.values())
    office_a = office_w / voltage
    with_heater_w = office_w + 1500
    with_heater_a = with_heater_w / voltage
    print(
        f"  Try It Yourself (§9) 15A office: {office_w:,.0f} W ({office_a:.2f} A) -> "
        f"adding 1,500 W heater = {with_heater_w:,.0f} W ({with_heater_a:.2f} A -> TRIPS)"
    )


def tire_metrics(width_mm: int, aspect_pct: int, rim_in: int) -> dict[str, float]:
    sidewall_mm = width_mm * (aspect_pct / 100.0)
    sidewall_in = sidewall_mm / 25.4
    diameter_in = rim_in + 2.0 * sidewall_in
    diameter_mm = diameter_in * 25.4
    circumference_in = math.pi * diameter_in
    circumference_ft = circumference_in / 12.0
    revs_per_mile = 5280.0 / circumference_ft
    return {
        "sidewall_mm": sidewall_mm,
        "sidewall_in": sidewall_in,
        "diameter_in": diameter_in,
        "diameter_mm": diameter_mm,
        "circumference_in": circumference_in,
        "revs_per_mile": revs_per_mile,
    }


def verify_tires() -> None:
    section_header("2. Tire Sidewall Geometry & Speedometer Error")
    stock = tire_metrics(225, 45, 17)
    oversized = tire_metrics(225, 55, 17)
    plus_one = tire_metrics(225, 40, 18)
    tiy_stock = tire_metrics(205, 55, 16)
    tiy_alt = tire_metrics(215, 55, 16)

    for label, m in [
        ("Stock 225/45R17", stock),
        ("Oversized 225/55R17", oversized),
        ("Plus-1 225/40R18", plus_one),
    ]:
        diff_pct = ((m["diameter_in"] - stock["diameter_in"]) / stock["diameter_in"]) * 100.0
        true_at_60 = 60.0 * (m["diameter_in"] / stock["diameter_in"])
        print(
            f"  {label:20s}: sidewall={m['sidewall_mm']:6.2f} mm ({m['sidewall_in']:.2f} in), "
            f"diam={m['diameter_in']:.2f} in ({m['diameter_mm']:.1f} mm), "
            f"rev/mi={m['revs_per_mile']:.1f}, delta={diff_pct:+.2f}%, "
            f"actual@60mph={true_at_60:.1f} mph"
        )

    diff_tiy = ((tiy_alt["diameter_in"] - tiy_stock["diameter_in"]) / tiy_stock["diameter_in"]) * 100.0
    true_tiy = 65.0 * (tiy_alt["diameter_in"] / tiy_stock["diameter_in"])
    print(
        f"\n  Try It Yourself (§15): 205/55R16 ({tiy_stock['diameter_in']:.2f} in) vs "
        f"215/55R16 ({tiy_alt['diameter_in']:.2f} in) -> delta={diff_tiy:+.2f}% "
        f"(within +/-3%), actual@65mph={true_tiy:.1f} mph"
    )


def hp_from_torque(torque_lb_ft: float, rpm: float) -> float:
    return (torque_lb_ft * rpm) / 5252.0


def verify_powertrains() -> None:
    section_header("3. Powertrain Physics: Torque, Horsepower, Efficiency & Cost")

    # Torque-to-HP examples
    examples = [
        ("ICE 2.0L sedan @ 2,000 RPM (110 lb-ft)", 110.0, 2000.0),
        ("ICE 2.0L sedan @ 4,400 RPM (150 lb-ft peak torque)", 150.0, 4400.0),
        ("ICE 2.0L sedan @ 6,000 RPM (145 lb-ft peak power)", 145.0, 6000.0),
        ("EV motor @ 1,500 motor RPM (260 lb-ft)", 260.0, 1500.0),
        ("EV motor @ 4,500 motor RPM (260 lb-ft)", 260.0, 4500.0),
        ("EV motor @ 9,000 motor RPM (140 lb-ft tapered)", 140.0, 9000.0),
        ("Try It Yourself (§24): 180 lb-ft @ 5,252 RPM", 180.0, 5252.0),
        ("Try It Yourself (§24): 240 lb-ft @ 3,000 RPM", 240.0, 3000.0),
    ]
    for label, tq, rpm in examples:
        hp = hp_from_torque(tq, rpm)
        kw = hp * 0.7457
        print(f"  {label:52s} -> {hp:6.1f} HP ({kw:5.1f} kW)")

    # Wheel torque via 9:1 single-speed reduction
    ev_motor_tq = 260.0
    gear_ratio = 9.0
    wheel_tq = ev_motor_tq * gear_ratio
    wheel_rpm = 1500.0 / gear_ratio
    print(
        f"\n  EV 9:1 reduction @ 1,500 motor RPM: wheel torque = {wheel_tq:,.0f} lb-ft "
        f"at {wheel_rpm:.1f} wheel RPM"
    )

    # Energy per mile & EPA MPGe (33.7 kWh = 1 gallon gasoline)
    kwh_per_gal = 33.7
    gas_mpg = 32.0
    gas_gal_per_mi = 1.0 / gas_mpg
    gas_chem_kwh_per_mi = gas_gal_per_mi * kwh_per_gal
    gas_eff = 0.25
    gas_wheel_kwh_per_mi = gas_chem_kwh_per_mi * gas_eff
    gas_waste_kwh_per_mi = gas_chem_kwh_per_mi * (1.0 - gas_eff)

    ev_mi_per_kwh_batt = 3.5
    ev_batt_kwh_per_mi = 1.0 / ev_mi_per_kwh_batt
    ev_mpge_batt = ev_mi_per_kwh_batt * kwh_per_gal
    ev_charge_eff = 0.90  # ~10% Level 2 AC-to-DC charging loss
    ev_wall_kwh_per_mi = ev_batt_kwh_per_mi / ev_charge_eff
    ev_mpge_wall = kwh_per_gal / ev_wall_kwh_per_mi
    ev_drivetrain_eff = 0.85
    ev_wheel_kwh_per_mi = ev_batt_kwh_per_mi * ev_drivetrain_eff

    print("\n  Energy per Mile (EPA 33.7 kWh/gal):")
    print(
        f"    Gas sedan (32 MPG): {gas_gal_per_mi:.5f} gal/mi = {gas_chem_kwh_per_mi:.3f} kWh/mi chemical -> "
        f"{gas_wheel_kwh_per_mi:.3f} kWh/mi to wheels (@25%), {gas_waste_kwh_per_mi:.3f} kWh/mi waste heat"
    )
    print(
        f"    EV crossover (3.5 mi/kWh batt): {ev_batt_kwh_per_mi:.3f} kWh/mi batt ({ev_mpge_batt:.1f} MPGe batt) -> "
        f"{ev_wheel_kwh_per_mi:.3f} kWh/mi to wheels (@85%)"
    )
    print(
        f"    EV crossover incl. 10% L2 charging loss: {ev_wall_kwh_per_mi:.3f} kWh/mi from wall "
        f"({ev_mpge_wall:.1f} MPGe wall-to-wheel)"
    )

    # Annual energy cost (12,000 miles/year)
    miles = 12000.0
    gas_price = 3.50
    home_elec = 0.16
    dcfc_elec = 0.48

    gas_gal_yr = miles / gas_mpg
    gas_cost_yr = gas_gal_yr * gas_price
    gas_cost_mi = gas_cost_yr / miles

    ev_kwh_yr = miles * ev_wall_kwh_per_mi
    ev_home_cost_yr = ev_kwh_yr * home_elec
    ev_home_cost_mi = ev_home_cost_yr / miles
    ev_dcfc_cost_yr = ev_kwh_yr * dcfc_elec
    ev_dcfc_cost_mi = ev_dcfc_cost_yr / miles

    savings_yr = gas_cost_yr - ev_home_cost_yr
    savings_pct = (savings_yr / gas_cost_yr) * 100.0

    print("\n  Annual Fuel/Electricity Cost (12,000 miles/yr):")
    print(
        f"    Gas sedan (32 MPG @ $3.50/gal):      {gas_gal_yr:6.1f} gal  -> "
        f"${gas_cost_yr:8.2f}/yr (${gas_cost_mi:.4f}/mi)"
    )
    print(
        f"    EV home L2 (@ $0.16/kWh wall):       {ev_kwh_yr:6.1f} kWh  -> "
        f"${ev_home_cost_yr:8.2f}/yr (${ev_home_cost_mi:.4f}/mi)"
    )
    print(
        f"    EV public DCFC (@ $0.48/kWh wall):   {ev_kwh_yr:6.1f} kWh  -> "
        f"${ev_dcfc_cost_yr:8.2f}/yr (${ev_dcfc_cost_mi:.4f}/mi)"
    )
    print(
        f"    Home L2 vs. Gas annual savings:      ${savings_yr:8.2f}/yr ({savings_pct:.1f}% lower)"
    )


def verify_5yr_maintenance() -> None:
    section_header("4. 5-Year Routine Maintenance Comparison (60,000 mi, Shop Pricing)")
    ice_items = [
        ("Oil & filter changes (10 x $85)", 850),
        ("Engine air filters (2 x $35)", 70),
        ("Cabin air filters (3 x $40)", 120),
        ("Spark plugs @ 60k mi", 280),
        ("Transmission fluid service", 240),
        ("Brake fluid flush", 140),
        ("Front brake pads & rotors", 480),
        ("1 set of 4 tires @ 45k mi", 720),
        ("12V battery replacement (yr 4)", 200),
        ("Wiper blades (5 sets x $35)", 175),
        ("Tire rotations (8 x $30)", 240),
    ]
    ev_items = [
        ("Oil & filter changes (none)", 0),
        ("Engine air filters (none)", 0),
        ("Cabin air filters (3 x $40)", 120),
        ("Spark plugs (none)", 0),
        ("Multi-speed trans fluid (none)", 0),
        ("Brake fluid flush + slide-pin lube", 200),
        ("Front brake pads (regen preserves)", 0),
        ("1 set of 4 EV-rated tires @ 35k mi", 960),
        ("12V auxiliary battery (yr 4)", 210),
        ("Wiper blades (5 sets x $35)", 175),
        ("Tire rotations (8 x $30)", 240),
    ]
    ice_total = sum(v for _, v in ice_items)
    ev_total = sum(v for _, v in ev_items)
    diff = ice_total - ev_total
    pct = (diff / ice_total) * 100.0
    for (iname, ival), (_, eval_) in zip(ice_items, ev_items):
        print(f"  {iname:38s}: ICE ${ival:5d} | EV ${eval_:5d}")
    print("-" * 72)
    print(
        f"  5-Year Routine Total                  : ICE ${ice_total:5d} | EV ${ev_total:5d} "
        f"(EV saves ${diff:,d} / {pct:.1f}%)"
    )


def verify_maya_budget() -> None:
    section_header("5. Maya's Year-1 Home + Two-Car Budget (DIY-First vs. Hire-Everything)")
    rows = [
        # (Category, Task, Maya Actual $, Full Pro/Dealer $)
        ("Home", "HVAC filters (4 x MERV 11)", 60, 180),
        ("Home", "Master bath toilet rebuild (flapper + fill valve)", 28, 260),
        ("Home", "Bathroom GFCI outlet swap (like-for-like)", 22, 210),
        ("Home", "Dryer vent cleaning (DIY brush kit)", 35, 165),
        ("Home", "Smoke/CO 10-yr combo detectors (2 units)", 90, 220),
        ("Home", "Water heater replacement (licensed plumber)", 1650, 1650),
        ("Gas Sedan", "2 x 0W-20 API SQ synthetic oil & filter changes", 76, 180),
        ("Gas Sedan", "Engine & cabin filters + wiper blades", 68, 195),
        ("Gas Sedan", "2 x tire rotations (local tire shop)", 60, 60),
        ("Gas Sedan", "P0302 misfire: coil + plugs (vetted indie vs dealer)", 310, 650),
        ("EV Crossover", "Cabin air filter + wiper blades", 52, 170),
        ("EV Crossover", "2 x tire rotations (with EV jack pucks)", 60, 60),
        ("EV Crossover", "Annual brake slide-pin inspection & lube (indie)", 110, 110),
    ]
    diy_total = sum(r[2] for r in rows)
    pro_total = sum(r[3] for r in rows)
    saved = pro_total - diy_total

    # Also compute routine-only (excluding the major water heater & P0302 repair)
    routine_diy = sum(r[2] for r in rows if "Water heater" not in r[1] and "P0302" not in r[1])
    routine_pro = sum(r[3] for r in rows if "Water heater" not in r[1] and "P0302" not in r[1])

    for cat, task, maya_cost, pro_cost in rows:
        print(f"  [{cat:12s}] {task:50s} | Maya: ${maya_cost:5d} | Pro: ${pro_cost:5d}")
    print("-" * 72)
    print(f"  Year-1 Routine Maintenance Only: Maya ${routine_diy:,d} vs. Full Pro ${routine_pro:,d} (Saved ${routine_pro - routine_diy:,d})")
    print(f"  Year-1 Grand Total (incl. Pro Repairs): Maya ${diy_total:,d} vs. Full Pro ${pro_total:,d} (Saved ${saved:,d} / {(saved / pro_total) * 100:.1f}%)")
    print(f"  One-time starter toolbelt + car kit investment: $385 -> Net Year-1 savings after buying tools: ${saved - 385:,d}")


def main() -> None:
    verify_nec_circuits()
    verify_tires()
    verify_powertrains()
    verify_5yr_maintenance()
    verify_maya_budget()


if __name__ == "__main__":
    main()

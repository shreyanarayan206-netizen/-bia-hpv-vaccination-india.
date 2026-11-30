"""Scenario and sensitivity analysis for the HPV vaccination BIA.
Varies vaccine price (UNICEF low to private-market high), administration
cost, uptake, and disease-cost offset. Produces a scenario table and a
tornado-style chart of Year-5 net budget impact.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_inputs():
    return pd.read_csv(os.path.join(BASE, "data", "inputs.csv")).set_index("parameter")["value"]

def net_impact(p, price, uptake, admin, offset):
    """Net budget impact in a steady-state year (Year 5 uptake)."""
    girls = p["target_population"] * uptake
    doses = girls * p["vaccine_doses_per_girl"] * p["dose_completion_rate"]
    gross = doses * price + doses * admin + girls * p["programme_overhead_per_girl"]
    return gross - girls * offset

def main():
    p = load_inputs()
    base_price = p["vaccine_price_per_dose"]
    base_uptake = p["uptake_year5"]
    base_admin = p["administration_cost_per_dose"]
    base_offset = p["disease_cost_averted_per_girl"]

    # --- Scenario 1: vaccine price scenarios (per dose, INR) ---
    price_scenarios = {
        "UNICEF low (INR 240)": 240,
        "Base: Gavi/UNICEF (INR 395)": base_price,
        "Gardasil intl tender (INR 1120)": 1120,
        "Private market (INR 3500)": 3500,
    }

    # --- One-way sensitivity ranges (Year 5) ---
    sensitivities = {
        "Vaccine price (240 - 1120)": ("price", 240, 1120),
        "Uptake (0.75 - 0.95)": ("uptake", 0.75, 0.95),
        "Admin cost (150 - 350)": ("admin", 150, 350),
        "Disease offset (200 - 700)": ("offset", 200, 700),
    }

    base = net_impact(p, base_price, base_uptake, base_admin, base_offset)

    rows = [{"Scenario": "Base case", "Net budget impact (INR crore)": round(base / 1e7, 1)}]
    for name, price in price_scenarios.items():
        if "Base" not in name:
            rows.append({"Scenario": f"Vaccine price: {name}",
                         "Net budget impact (INR crore)": round(net_impact(p, price, base_uptake, base_admin, base_offset) / 1e7, 1)})

    tornado = []
    for name, (param, lo, hi) in sensitivities.items():
        kwargs = {"price": base_price, "uptake": base_uptake, "admin": base_admin, "offset": base_offset}
        kwargs[param] = lo
        lo_val = net_impact(p, **kwargs)
        kwargs[param] = hi
        hi_val = net_impact(p, **kwargs)
        tornado.append({"Parameter": name, "Low": lo_val / 1e7, "High": hi_val / 1e7})

    scen_df = pd.DataFrame(rows)
    torn_df = pd.DataFrame(tornado)
    print("=== Scenario Analysis (Year-5 net budget impact) ===")
    print(scen_df.to_string(index=False))
    print("\n=== One-way Sensitivity (Year-5 net budget impact, INR crore) ===")
    print(torn_df.to_string(index=False))

    # Tornado chart
    fig, ax = plt.subplots(figsize=(9, 5))
    for i, row in torn_df.iterrows():
        lo, hi = min(row["Low"], row["High"]), max(row["Low"], row["High"])
        ax.barh(row["Parameter"], hi - lo, left=lo, color="#2a7f62", alpha=0.8)
    ax.axvline(base / 1e7, color="black", linestyle="--", label=f"Base case ({base/1e7:,.0f})")
    ax.set_xlabel("Year-5 net budget impact (INR crore)")
    ax.set_title("One-way Sensitivity Analysis: HPV Vaccination BIA")
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(BASE, "figures", "sensitivity_tornado.png"), dpi=150)
    print("\nChart saved to figures/sensitivity_tornado.png")

if __name__ == "__main__":
    main()

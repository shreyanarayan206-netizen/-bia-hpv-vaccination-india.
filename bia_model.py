"""Budget Impact Analysis: HPV vaccination in India.
Static cost-calculator model following ISPOR BIA good practice.
Reads inputs from data/inputs.csv and prints annual budget impact.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_inputs():
    return pd.read_csv(os.path.join(BASE, "data", "inputs.csv")).set_index("parameter")["value"]

def main():
    p = load_inputs()

    population = p["target_population"]
    doses = p["vaccine_doses_per_girl"]
    price = p["vaccine_price_per_dose"]
    admin = p["administration_cost_per_dose"]
    overhead = p["programme_overhead_per_girl"]
    completion = p["dose_completion_rate"]
    cost_averted = p["disease_cost_averted_per_girl"]
    horizon = int(p["time_horizon"])

    uptake = [p[f"uptake_year{i}"] for i in range(1, horizon + 1)]

    rows = []
    for year, u in enumerate(uptake, start=1):
        girls_vaccinated = population * u
        doses_delivered = girls_vaccinated * doses * completion
        vaccine_cost = doses_delivered * price
        admin_cost = doses_delivered * admin
        overhead_cost = girls_vaccinated * overhead
        gross_impact = vaccine_cost + admin_cost + overhead_cost
        offset = girls_vaccinated * cost_averted
        net_impact = gross_impact - offset
        rows.append({
            "Year": year,
            "Uptake": u,
            "Girls vaccinated": round(girls_vaccinated),
            "Gross cost (INR)": round(gross_impact),
            "Cost offset (INR)": round(offset),
            "Net budget impact (INR)": round(net_impact),
            "Net cost per girl (INR)": round(net_impact / girls_vaccinated, 2),
        })

    results = pd.DataFrame(rows)
    print("=== Annual Budget Impact: HPV Vaccination ===")
    print(results.to_string(index=False))

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(results["Year"], results["Net budget impact (INR)"] / 1e7, color="#2a7f62")
    ax.set_xlabel("Year")
    ax.set_ylabel("Net budget impact (INR crore)")
    ax.set_title("Net Budget Impact of HPV Vaccination (5-year horizon)")
    fig.tight_layout()
    fig.savefig(os.path.join(BASE, "figures", "annual_budget_impact.png"), dpi=150)
    print("\nChart saved to figures/annual_budget_impact.png")

if __name__ == "__main__":
    main()

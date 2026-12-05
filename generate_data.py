import numpy as np
import pandas as pd

# Duka Electronics dataset
rng = np.random.default_rng(2026)
n = 1000
products = {
    "Phone": 15000,
    "Laptop": 65000,
    "Headphones": 2500,
    "Tablet": 28000,
    "Charger": 1200
}
sales = pd.DataFrame({
    "order_id": range(1001, 1001 + n),
    "order_date": pd.to_datetime("2026-01-01")
                  + pd.to_timedelta(rng.integers(0, 180, n), unit="D"),
    "branch": rng.choice(
        ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"],
        n, p=[0.4, 0.2, 0.15, 0.15, 0.1]
    ),
    "product": rng.choice(list(products), n),
    "quantity": rng.integers(1, 6, n),
    "channel": rng.choice(
        ["In-store", "Online", "Phone order"], n,
        p=[0.55, 0.35, 0.10]
    ),
})
sales["unit_price"] = sales["product"].map(products)
sales.to_csv("duka_sales.csv", index=False)

# Mobile money agent network dataset
rng = np.random.default_rng(44)
n = 600
agents = pd.DataFrame({
    "agent_id": [f"AG{i:03d}" for i in range(1, 21)],
    "county": rng.choice(
        ["Nairobi", "Kiambu", "Nakuru", "Mombasa", "Kisumu"], 20
    ),
    "onboarded": pd.date_range(
        "2024-01-01", periods=20, freq="MS"
    ).strftime("%Y-%m-%d"),
})
txns = pd.DataFrame({
    "txn_id": [f"TX{i:05d}" for i in range(1, n + 1)],
    "agent_id": rng.choice(agents["agent_id"], n),
    "txn_type": rng.choice(
        ["Deposit", "withdrawal", "DEPOSIT ", "Withdrawal", "deposit"], n
    ),
    "amount": rng.lognormal(7.5, 0.8, n).round(0).astype(str),
    "txn_date": (
        pd.to_datetime("2026-03-01")
        + pd.to_timedelta(rng.integers(0, 60, n), unit="D")
    ).strftime("%Y-%m-%d"),
})
idx = rng.choice(n, 30, replace=False)
txns.loc[idx[:15], "amount"] = np.nan
txns.loc[idx[15:20], "amount"] = "N/A"
txns.loc[idx[20:25], "amount"] = "250000"
txns.loc[idx[25:], "txn_date"] = (
    txns.loc[idx[25:], "txn_date"].str.replace("-", "/")
)
txns = pd.concat(
    [txns, txns.sample(12, random_state=1)], ignore_index=True
)
txns.loc[
    rng.choice(len(txns), 8, replace=False), "agent_id"
] = "AG099"
agents.to_csv("agents.csv", index=False)
txns.to_csv("agent_transactions.csv", index=False)
print("All datasets generated successfully.")


# Student Performance Dataset
rng = np.random.default_rng(55)
n = 1200

students = pd.DataFrame({
    "student_id": range(1, n + 1),
    "county": rng.choice(
        ["Nairobi", "Kisumu", "Nakuru", "Mombasa", "Nyeri", "Turkana"], n
    ),
    "school_type": rng.choice(
        ["Public", "Private"], n, p=[0.75, 0.25]
    ),
    "gender": rng.choice(["F", "M"], n),
    "attendance_rate": rng.beta(8, 2, n).round(2),
    "study_hours": rng.gamma(2.5, 2.0, n).round(1),
})

base = (
    35 + 30 * students["attendance_rate"]
    + 2.2 * students["study_hours"]
    + np.where(students["school_type"] == "Private", 6, 0)
)

students["math"] = (
    base + rng.normal(0, 8, n)
).clip(0, 100).round(0)

students["english"] = (
    base + rng.normal(3, 7, n)
).clip(0, 100).round(0)

students["science"] = (
    base + rng.normal(-2, 9, n)
).clip(0, 100).round(0)

students.to_csv("student_performance.csv", index=False)
